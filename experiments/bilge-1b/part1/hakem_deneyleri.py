"""Hakem raporundan sonra eklenen kontroller. Model çalıştırır, sonuc/<model>_hakem.json yazar.

1. Rol × ad sırası: 12 fiil × 4 olay = 48 aile, her ailede bir kaynak ve altı aday.
2. Bozuk yazılmış query: 48 query Türkçe karaktersiz ve aynı sayıda rastgele harf hatasıyla.
3. 79 analogy sorusunda yalnız son sözcük kontrolü.
4. Bilge'nin en dar marjlı kararları float32 ile (yalnız --fp32).
"""
import argparse
import gc
import json
import os
import random
from pathlib import Path

import torch

from semeval.core.model_profiles import load_encoder, load_profiles
from semeval.core.runner import run_record
from semeval.metrics.similarity_metrics import cosine

BURASI = Path(__file__).resolve().parent
SORU = BURASI.parents[2] / "data" / "test_data_v4_1.json"
G = json.loads(SORU.read_text())["tasks"]

# (fiil, kaynakta fiilden önce gelen ek söz)
FIIL = [("aradı", "telefonla"), ("ziyaret etti", "evinde"), ("davet etti", "düğüne"), ("eleştirdi", "toplantıda"),
        ("uyardı", "sertçe"), ("bekledi", "durakta"), ("kandırdı", "kolayca"), ("affetti", "sonunda"),
        ("takip etti", "gizlice"), ("savundu", "herkese karşı"), ("şikâyet etti", "müdüre"), ("kutladı", "içtenlikle")]
AD = ["Ece", "Mine", "Ali", "Can", "Selin", "Mert", "Zehra", "Kerem", "Deniz", "Burak", "Elif", "Okan",
      "Ayşe", "Hakan", "Leyla", "Tarık", "Nil", "Emre", "Gül", "Onur", "Pınar", "Umut", "Sevgi", "Barış"]


def i_hali(ad):
    """Özel ada belirtme eki: Ece'yi, Can'ı, Gül'ü, Onur'u."""
    unlu = [c for c in ad.lower().replace("i̇", "i") if c in "aeıioöuü"][-1]
    ek = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}[unlu]
    return f"{ad}'{'y' if ad[-1] in 'aeıioöuü' else ''}{ek}"


def aileler():
    """A: aynı rol aynı sıra, B: aynı rol ters sıra, C: ters rol aynı sıra, D: ters rol ters sıra.

    Z ve Y zaman kontrolü: rol aynı, zaman farklı; Z kaynakla aynı ad sırasında, Y ters sırada.
    Ailelerin yarısında kaynak yapanla, yarısında yapılanla başlar.
    """
    ad = list(AD)
    random.Random(13).shuffle(ad)
    out = []
    for f, (fiil, ek) in enumerate(FIIL):
        for k in range(4):
            x, y = ad[(2 * (f + 3 * k) + k) % 24], ad[(2 * (f + 3 * k) + k + 1 + 2 * k) % 24]
            assert x != y

            def c(yapan, yapilan, yapan_once, zaman="dün", s=""):
                a, b = (yapan, i_hali(yapilan)) if yapan_once else (i_hali(yapilan), yapan)
                return f"{a} {zaman} {b} {s}{fiil}."
            once = k % 2 == 0
            out.append(dict(id=f"rol{f * 4 + k + 1:02}", fiil=fiil, yapan_once=once, kaynak=c(x, y, once, s=ek + " "),
                            A=c(x, y, once), B=c(x, y, not once), C=c(y, x, not once), D=c(y, x, once),
                            Z=c(x, y, once, "geçen ay"), Y=c(x, y, not once, "geçen ay")))
    return out


TR = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


def bozuk(s, tohum):
    """(Türkçe karaktersiz, aynı sayıda harfi rastgele komşusuyla değiştirilmiş) iki sürüm."""
    asc = s.translate(TR)
    n = sum(a != b for a, b in zip(s, asc))
    r = random.Random(tohum)
    yer = [i for i, ch in enumerate(s) if ch.isalpha()]
    h = list(s)
    for i in r.sample(yer, min(n, len(yer))):
        h[i] = r.choice([c for c in "abcdefghijklmnoprstuvyz" if c != h[i].lower()])
    return asc, "".join(h), n


def retrieval(enc, b):
    ir = G["information_retrieval"]
    bid = list(ir["corpus"])
    V = enc.encode([ir["corpus"][c] for c in bid], role="document", batch_size=b, convert_to_tensor=True)
    q = list(ir["queries"])
    surum = {"temiz": [ir["queries"][k] for k in q]}
    boz = [bozuk(ir["queries"][k], k) for k in q]
    surum["karaktersiz"], surum["rastgele"] = [x[0] for x in boz], [x[1] for x in boz]
    out = {"degisen_harf": dict(zip(q, [x[2] for x in boz])), "metin": {s: dict(zip(q, t)) for s, t in surum.items()}}
    for s, t in surum.items():
        sira = cosine(enc.encode(t, role="query", batch_size=b, convert_to_tensor=True), V).argsort(dim=1, descending=True)
        out[s] = {k: next(n for n, i in enumerate(sira[j].tolist(), 1) if ir["relevant_docs"][k].get(bid[i]) == 2) for j, k in enumerate(q)}
    return out


def analoji(enc, b):
    va = G["vector_arithmetic"]
    soz = sorted({x[k] for x in va["analogies"] for k in "abcd"} | set(va["config"]["extra_candidates"]))
    v = dict(zip(soz, enc.encode(soz, role="sts", batch_size=b, convert_to_tensor=True).float()))
    M = torch.stack([v[w] for w in soz])
    out = {}
    for x in va["analogies"]:
        def sira(h):
            s = [soz[i] for i in cosine(h, M)[0].argsort(descending=True).tolist() if soz[i] not in (x["a"], x["b"], x["c"])]
            return s.index(x["d"]) + 1
        out[x["id"]] = dict(vektor=sira(v[x["a"]] - v[x["b"]] + v[x["c"]]), yalniz=sira(v[x["c"]]))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", nargs="*", default=list(load_profiles()))
    p.add_argument("--cihaz", default="auto")
    p.add_argument("--yigin", type=int, default=8)
    p.add_argument("--fp32", action="store_true")
    a = p.parse_args()
    if a.fp32:
        enc = load_encoder("bilge-1b", device=a.cihaz, dtype="float32")
        u = {t["id"]: t for t in G["semantic_similarity"]["triplets"]}
        u.update({t["id"]: dict(anchor=t["original"], positive=t["modified"], negative=t["contrast"]) for t in G["linguistic_robustness"]["morphology"]})
        out = {}
        for i in ("tf79", "tf97", "tf100", "tf58", "tf103", "m9", "m39"):
            v = enc.encode([u[i][k] for k in ("anchor", "positive", "negative")], role="sts", batch_size=1, convert_to_tensor=True)
            out[i] = (cosine(v[0], v[1]) - cosine(v[0], v[2])).item()
        (BURASI / "sonuc" / "bilge-1b_fp32.json").write_text(json.dumps(dict(kosu=run_record(enc, os.path.relpath(SORU), batch_size=1), marj=out), indent=1) + "\n")
        print(out)
        return
    aile = aileler()
    for ad in a.model:
        enc = load_encoder(ad, device=a.cihaz)
        metin = [x[k] for x in aile for k in ("kaynak", *"ABCDZY")]
        v = enc.encode(metin, role="sts", batch_size=a.yigin, convert_to_tensor=True).float()
        rol = []
        for n, x in enumerate(aile):
            w = v[7 * n:7 * n + 7]
            rol.append(dict(x, skor=dict(zip("ABCDZY", cosine(w[0], w[1:])[0].tolist()))))
        out = dict(kosu=run_record(enc, os.path.relpath(SORU), batch_size=a.yigin), rol=rol, query=retrieval(enc, a.yigin), analoji=analoji(enc, a.yigin))
        (BURASI / "sonuc" / f"{ad}_hakem.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
        print(ad, "tamam", flush=True)
        del enc, v
        gc.collect()
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
