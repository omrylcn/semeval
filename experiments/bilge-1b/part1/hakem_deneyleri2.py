"""İkinci kontrol turu. sonuc/<model>_hakem2.json yazar.

1. Ters ilişki, ad sırası dengeli: 8 ilişki × 6 ad çifti = 48 aile.
2. Query'de rastgele harf hatası, 20 ayrı rastgele deneme.
"""
import argparse
import gc
import json
import os
from pathlib import Path

import torch
from hakem_deneyleri import AD, SORU, G, bozuk

from semeval.core.model_profiles import load_encoder, load_profiles
from semeval.core.runner import run_record
from semeval.metrics.similarity_metrics import cosine

BURASI = Path(__file__).resolve().parent
# (ilişki, ters ilişki); {a} yalın ad, {b} ayrılma durumunda ad
TERS = [("{a}, {b} önce geldi.", "{a}, {b} sonra geldi."), ("{a}, {b} daha uzun.", "{a}, {b} daha kısa."), ("{a}, {b} daha yaşlı.", "{a}, {b} daha genç."),
        ("{a}, {b} daha hızlı.", "{a}, {b} daha yavaş."), ("{a}, {b} daha zengin.", "{a}, {b} daha fakir."), ("{a}, {b} daha güçlü.", "{a}, {b} daha zayıf."),
        ("{a}, {b} erken kalktı.", "{a}, {b} geç kalktı."), ("{a}, {b} çok puan aldı.", "{a}, {b} az puan aldı.")]


def den(ad):
    """Ayrılma eki: Ali'den, Mert'ten, Can'dan, Barış'tan."""
    unlu = [c for c in ad.lower().replace("i̇", "i") if c in "aeıioöuü"][-1]
    return f"{ad}'{'t' if ad[-1] in 'çfhkpsşt' else 'd'}{'a' if unlu in 'aıou' else 'e'}n"


def aileler():
    """D: aynı bilgi (adlar ve ilişki ters). Y1: adlar aynı sırada, ilişki ters. Y2: adlar ters, ilişki aynı.

    D ile Y2'nin ad sırası aynıdır; aralarındaki seçimde ad sırası ipucu vermez.
    """
    out = []
    for r, (i, t) in enumerate(TERS):
        for k in range(6):
            x, y = AD[(4 * k + r) % 24], AD[(4 * k + r + 2) % 24]
            p, q = (i, t) if k % 2 == 0 else (t, i)
            out.append(dict(id=f"ters2_{r * 6 + k + 1:02}", kaynak=p.format(a=x, b=den(y)), D=q.format(a=y, b=den(x)),
                            Y1=q.format(a=x, b=den(y)), Y2=p.format(a=y, b=den(x))))
    return out


def rastgele(enc, b, n=20):
    ir = G["information_retrieval"]
    bid, q = list(ir["corpus"]), list(ir["queries"])
    V = enc.encode([ir["corpus"][c] for c in bid], role="document", batch_size=b, convert_to_tensor=True)

    def ilk(t):
        enk = cosine(enc.encode(t, role="query", batch_size=b, convert_to_tensor=True), V).argmax(dim=1).tolist()
        return [ir["relevant_docs"][k].get(bid[i]) == 2 for k, i in zip(q, enk)]
    temiz = ilk([ir["queries"][k] for k in q])
    out = []
    for s in range(n):
        y = ilk([bozuk(ir["queries"][k], f"{s}-{k}")[1] for k in q])
        out.append(dict(kayip=sum(a and not c for a, c in zip(temiz, y)), kazanc=sum(c and not a for a, c in zip(temiz, y))))
    return dict(temiz=sum(temiz), deneme=out)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", nargs="*", default=list(load_profiles()))
    p.add_argument("--cihaz", default="auto")
    p.add_argument("--yigin", type=int, default=8)
    a = p.parse_args()
    aile = aileler()
    for ad in a.model:
        enc = load_encoder(ad, device=a.cihaz)
        v = enc.encode([x[k] for x in aile for k in ("kaynak", "D", "Y1", "Y2")], role="sts", batch_size=a.yigin, convert_to_tensor=True)
        ters = [dict(x, skor=dict(zip(("D", "Y1", "Y2"), cosine(v[4 * n], v[4 * n + 1:4 * n + 4])[0].tolist()))) for n, x in enumerate(aile)]
        out = dict(kosu=run_record(enc, os.path.relpath(SORU), batch_size=a.yigin), ters=ters, query=rastgele(enc, a.yigin))
        (BURASI / "sonuc" / f"{ad}_hakem2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
        print(ad, "tamam", flush=True)
        del enc, v
        gc.collect()
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
