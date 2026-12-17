"""TR-EmbedEval v4.1 kayıtlarından bölümdeki bütün sayılar. Model çalıştırmaz, arşivlenmiş puanları okur."""
import json
import re
from collections import Counter
from math import comb, log, log2
from pathlib import Path

BOLUM = Path(__file__).resolve().parents[1]
KOK = BOLUM.parents[2]
MODEL = {"bilge-1b": "Bilge", "ytu-cosmos-e5-large": "YTÜ E5", "bge-m3": "BGE-M3", "qwen3-emb-0.6b": "Qwen3"}
MS = list(MODEL)
B = MS[0]
IR, TR, LR, AN = json.loads((KOK / "data/test_data_v4_1.json").read_text())["tasks"].values()
_r = {m: json.loads((BOLUM / f"sonuc/{m}.json").read_text())["task_results"] for m in MS}
P = [{m: {r["id"]: r for r in _r[m][i]["item_scores"]} for m in MS} for i in range(4)]
YAZIM = {m: _r[m][2]["metrics"]["typo"] for m in MS}
KARSIT_ORT = _r[B][2]["metrics"]["negation"]["avg_similarity"]

# Retrieval
rel = IR["relevant_docs"]
sira = {m: {q: next((i + 1 for i, c in enumerate(P[0][m][q]["top_ids"]) if rel[q].get(c) == 2), 99) for q in rel} for m in MS}


def _ndcg(m, q):
    def d(v):
        return sum(x / log2(i + 2) for i, x in enumerate(v[:10]))
    return d([rel[q].get(c, 0) for c in P[0][m][q]["top_ids"]]) / d(sorted(rel[q].values(), reverse=True))


ndcg = {m: sum(_ndcg(m, q) for q in rel) / len(rel) for m in MS}

assert all(abs(_ndcg(m, q) - P[0][m][q]["ndcg@10"]) < 1e-9 for m in MS for q in rel)



def bm25(k1=1.5, b=0.75):
    """Klasik arama: Türkçe küçük harf, noktalama yok, köke inilmiyor. Ortalama nDCG@10."""
    def tok(t):
        return re.findall(r"\w+", t.replace("İ", "i").replace("I", "ı").lower())
    D = {c: tok(t) for c, t in IR["corpus"].items()}
    ort = sum(map(len, D.values())) / len(D)
    df = Counter(w for t in D.values() for w in set(t))
    out = []
    for q, t in IR["queries"].items():
        p = {}
        for c, d in D.items():
            tf = Counter(d)
            p[c] = sum(log(1 + (len(D) - df[w] + 0.5) / (df[w] + 0.5)) * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / ort)) for w in tok(t) if w in tf)
        g = [rel[q].get(c, 0) for c in sorted(p, key=lambda c: -p[c])[:10]]
        ideal = sorted(rel[q].values(), reverse=True)[:10]
        out.append(sum(x / log2(i + 2) for i, x in enumerate(g)) / sum(x / log2(i + 2) for i, x in enumerate(ideal)))
    return sum(out) / len(out)


assert round(bm25(), 3) == 0.525

# Triplet
uclu = {t["id"]: t for t in TR["triplets"]}
zor = [t for t in uclu.values() if t["difficulty"] == "zor"]
D1 = {m: {i: P[1][m][i]["pos_sim"] > P[1][m][i]["neg_sim"] for i in uclu} for m in MS}
ETTIRGEN = {"tf97", "tf100", "tf102", "tf103"}  # "ek" türündeki ödetti, pişirtti, yazdırdım, okuttu
kim = [t["id"] for t in zor if t["category"] in ("rol", "çatı") or t["id"] in ETTIRGEN]
diger = [t["id"] for t in zor if t["id"] not in kim]


def harf(a, b):
    """Üçlü harf örtüşmesi (Dice). Yazılışça benzerlik."""
    def g(s):
        s = " " + s.replace("İ", "i").replace("I", "ı").lower() + " "
        return Counter(s[i:i + 3] for i in range(len(s) - 2))
    a, b = g(a), g(b)
    return 2 * sum((a & b).values()) / (sum(a.values()) + sum(b.values()))


yakin = [t["id"] for t in zor if harf(t["anchor"], t["negative"]) > harf(t["anchor"], t["positive"])]

# Dilsel dayanıklılık
morf = {t["id"]: t for t in LR["morphology"]}
karsit = {t["id"]: t for t in LR["negation"]}
D2 = {m: {i: P[2][m][i]["pos_sim"] > P[2][m][i]["neg_sim"] for i in morf} for m in MS}
K = {m: {i: all(P[2][m][f"{i}/{d}"]["pos_sim"] > P[2][m][f"{i}/{d}"]["neg_sim"] for d in "AB") for i in karsit} for m in MS}
COGUL = ["m9", "m16", "m22", "m25", "m36", "m37", "m39"]  # çeldiricisi yalnız tekili çoğul yapanlar

# Analogy
ana = {t["id"]: t for t in AN["analogies"]}
R = {m: {i: P[3][m][i]["rank"] for i in ana} for m in MS}
_g = {
    "Ekler": lambda c: c.startswith("morfoloji"),
    "Aile ve cinsiyet": lambda c: c == "cinsiyet",
    "Hayvanlar": lambda c: c.startswith("hayvan"),
    "Ülke ve dil": lambda c: c == "ülke_dil",
    "Ülke ve şehir": lambda c: c == "coğrafya",
    "Meslek, alet, organ": lambda c: c.startswith("meslek") or c in ("organ_işlev", "üye_topluluk"),
    "Karşıt sözcükler": lambda c: c in ("sıfat_karşıtlığı", "zıtlık", "derece", "karşılıklı_roller"),
    "Ülke ve para birimi": lambda c: c == "para_ülke",
    "Ülke ve borsa endeksi": lambda c: c == "borsa_ülke",
    "Finans kurumları": lambda c: c in ("merkez_bankası", "düzenleyici_kurum"),
}
gruplar = {g: [i for i, t in ana.items() if f(t["category"])] for g, f in _g.items()}
_var = {i for v in gruplar.values() for i in v}
gruplar["Öteki finans kavramları"] = [i for i in ana if i not in _var]
gp = {g: sum(R[B][i] == 1 for i in v) for g, v in gruplar.items()}

DOGRU = [{m: {q: s == 1 for q, s in sira[m].items()} for m in MS}, D1, D2, K, {m: {i: r == 1 for i, r in R[m].items()} for m in MS}]


def esli(g, m):
    """Yalnız Bilge'nin ve yalnız öteki modelin bildiği soru sayısı, kesin McNemar p değeri."""
    a, b = DOGRU[g][B], DOGRU[g][m]
    x, y = sum(a[i] and not b[i] for i in a), sum(b[i] and not a[i] for i in a)
    n = x + y
    return x, y, min(1, 2 * sum(comb(n, i) for i in range(min(x, y) + 1)) / 2**n) if n else 1


def say(d, ids):
    return sum(d[i] for i in ids)


# Metinde elle yazılan sayılar. Veri değişirse derleme durur.
assert [sum(s <= k for s in sira[B].values()) for k in (1, 2)] == [43, 48]
assert len(IR["corpus"]) == 305 and sum(map(len, IR["hard_negatives"].values())) == 274
assert all(P[0][m]["q10"]["top_ids"][0] == "c177" for m in MS)
assert (sum(D1[B].values()), say(D1[B], [t["id"] for t in zor])) == (151, 64)
assert (len(kim), say(D1[B], kim), len(diger), say(D1[B], diger)) == (20, 14, 52, 50)
assert (len(yakin), say(D1[B], yakin), sum(not D1[B][t["id"]] and t["id"] in yakin for t in zor)) == (34, 27, 7)
assert (sum(D2[B].values()), say(D2[B], COGUL)) == (35, 3)
assert [sum(K[m].values()) for m in MS] == [40, 39, 38, 33] and not any(K[m]["n38"] for m in MS[1:])
assert (sum(r == 1 for r in R[B].values()), sum(r <= 5 for r in R[B].values())) == (44, 69)
assert sum(map(len, gruplar.values())) == 79 and gp["Ekler"] == 15


def iliski(m):
    """Cümle çiftlerinin benzerlikleri, aralarındaki anlam ilişkisine göre."""
    T, N = P[1][m], [r for i, r in P[2][m].items() if "/" in i]
    karsi = ("olumsuzluk", "zıtlık")
    return {
        "Aynı anlam": [T[i]["pos_sim"] for i in uclu] + [r["pos_sim"] for r in N],
        "Kim yaptı değişmiş": [T[i]["neg_sim"] for i in kim],
        "Başka bir ayrıntı değişmiş": [T[i]["neg_sim"] for i in diger if uclu[i]["category"] not in karsi],
        "Karşıt anlam": [r["neg_sim"] for r in N] + [T[t["id"]]["neg_sim"] for t in zor if t["category"] in karsi],
        "Aynı konu, başka olay": [T[i]["neg_sim"] for i, t in uclu.items() if t["difficulty"] == "orta"],
        "Başka konu": [T[i]["neg_sim"] for i, t in uclu.items() if t["difficulty"] == "kolay"],
    }


ILISKI = {m: iliski(m) for m in MS}
kim_pos = sum(P[1][B][i]["pos_sim"] for i in kim) / len(kim)
kim_neg = sum(P[1][B][i]["neg_sim"] for i in kim) / len(kim)


def ornek_adaylari():
    """Gruplardaki cümle çiftleri ve Bilge puanları: (metin, metin, puan, kimlik)."""
    T, N = P[1][B], {i: r for i, r in P[2][B].items() if "/" in i}
    karsi = ("olumsuzluk", "zıtlık")

    def t(i, yon):
        return uclu[i]["anchor"], uclu[i][yon], T[i]["pos_sim" if yon == "positive" else "neg_sim"], i

    def n(i):
        k, d = i.split("/")
        x = karsit[k]
        return (x["sentence1"], x["rewrite2"], N[i]["neg_sim"], i) if d == "A" else (x["sentence2"], x["rewrite1"], N[i]["neg_sim"], i)
    return {
        "Aynı anlam": [t(i, "positive") for i in uclu],
        "Kim yaptı değişmiş": [t(i, "negative") for i in kim],
        "Başka bir ayrıntı değişmiş": [t(i, "negative") for i in diger if uclu[i]["category"] not in karsi],
        "Karşıt anlam": [n(i) for i in N] + [t(x["id"], "negative") for x in zor if x["category"] in karsi],
        "Aynı konu, başka olay": [t(i, "negative") for i, x in uclu.items() if x["difficulty"] == "orta"],
        "Başka konu": [t(i, "negative") for i, x in uclu.items() if x["difficulty"] == "kolay"],
    }

# Hakem incelemesinden sonra eklenen kontroller (hakem_deneyleri.py)
HAK = {m: json.loads((BOLUM / f"sonuc/{m}_hakem.json").read_text()) for m in MS}
FP32 = json.loads((BOLUM / "sonuc/bilge-1b_fp32.json").read_text())["marj"]
etiket = Counter(tuple(sorted(v.values(), reverse=True)) for v in rel.values())


def capraz(m):
    """72 zor üçlü: (rol farkı var mı, yanlış aday yazılışça yakın mı) -> (doğru, örnek)."""
    t = {}
    for x in zor:
        k = (x["id"] in kim, x["id"] in yakin)
        a, b = t.get(k, (0, 0))
        t[k] = (a + D1[m][x["id"]], b + 1)
    return t


def rol(m, x, y):
    """48 ailede x adayının y'den yakın bulunduğu aile sayısı."""
    return sum(a["skor"][x] > a["skor"][y] for a in HAK[m]["rol"])


def rol_marj(m, x, y):
    return sum(a["skor"][x] - a["skor"][y] for a in HAK[m]["rol"]) / 48


def query_kayip(m, surum):
    """Temiz yazımda ilk sırada olan query'lerden kaçı bu yazımda ilk sırayı kaybetti, kaçı kazandı."""
    q = HAK[m]["query"]
    ilk = [k for k, v in q["temiz"].items() if v == 1]
    return sum(q[surum][k] > 1 for k in ilk), sum(v == 1 and k not in ilk for k, v in q[surum].items()), len(ilk)


def yalniz(m):
    return sum(x["yalniz"] == 1 for x in HAK[m]["analoji"].values())


def medyan(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def marjlar(m, ids):
    return [P[1][m][i]["pos_sim"] - P[1][m][i]["neg_sim"] for i in ids]


_p = sorted((esli(g, m)[2], g, m) for g in range(5) for m in MS[1:])
HOLM, _e = {}, 0
for _k, (_v, _g2, _m) in enumerate(_p):
    _e = max(_e, min(1, _v * (15 - _k)))
    HOLM[_g2, _m] = _e

assert capraz(B) == {(False, False): (26, 27), (False, True): (24, 25), (True, False): (11, 11), (True, True): (3, 9)}
assert [rol(B, *c) for c in ("AD", "AC", "BD", "BC", "BZ")] == [48, 47, 26, 14, 48]
assert [rol(m, "B", "C") for m in MS] == [14, 34, 36, 0]
assert [query_kayip(B, s) for s in ("karaktersiz", "rastgele")] == [(3, 0, 43), (10, 2, 43)]
assert [yalniz(m) for m in MS] == [20, 9, 7, 5]
assert [k for k, v in HOLM.items() if v < 0.05] == [(4, MS[3]), (0, MS[3]), (1, MS[3]), (4, MS[2])]
assert all(v < 0 for k, v in FP32.items() if k not in ("tf58", "tf103")) and FP32["tf58"] > 0 and FP32["tf103"] > 0
assert etiket[(2,)] == 39 and sum(etiket.values()) == 48

HAK2 = {m: json.loads((BOLUM / f"sonuc/{m}_hakem2.json").read_text()) for m in MS}


def ters2(m, x, y):
    return sum(a["skor"][x] > a["skor"][y] for a in HAK2[m]["ters"])


RAST = {m: [x["kayip"] for x in HAK2[m]["query"]["deneme"]] for m in MS}
assert (ters2(B, "D", "Y1"), ters2(B, "D", "Y2")) == (0, 0) and all(ters2(m, "D", "Y2") == 0 for m in MS)
assert (sum(RAST[B]) / 20, min(RAST[B]), max(RAST[B])) == (12, 8, 18) and all(x > query_kayip(B, "karaktersiz")[0] for x in RAST[B])

_dogru_yakin = [a for a in HAK[B]["rol"] if harf(a["kaynak"], a["B"]) > harf(a["kaynak"], a["C"])]
assert (len(_dogru_yakin), sum(a["skor"]["B"] > a["skor"]["C"] for a in _dogru_yakin)) == (47, 13)
assert sum(R[B][i] == 1 and x["yalniz"] == 1 for i, x in HAK[B]["analoji"].items()) == 18


def gecis(m, dogru=("A", "B"), yanlis="C"):
    """Yanlış cümle sabit, doğru cümlede adların yeri değişiyor: (doğrudan yanlışa, yanlıştan doğruya) geçen aile."""
    a, b = ([x["skor"][k] > x["skor"][yanlis] for x in HAK[m]["rol"]] for k in dogru)
    return sum(p and not q for p, q in zip(a, b)), sum(q and not p for p, q in zip(a, b))


RAST_KAZANC = {m: [x["kazanc"] for x in HAK2[m]["query"]["deneme"]] for m in MS}


def rast_dogru(m):
    """20 rastgele bozmada ilk sırada kalan ve yeni gelen doğruların ortalaması, /48."""
    return query_kayip(m, "karaktersiz")[2] + (sum(RAST_KAZANC[m]) - sum(RAST[m])) / 20


assert [gecis(m) for m in MS] == [(33, 0), (12, 0), (10, 0), (38, 0)] and gecis(B, yanlis="D") == (22, 0)
assert len({x["fiil"] for x in HAK[B]["rol"] if x["skor"]["A"] > x["skor"]["C"] > x["skor"]["B"]}) == 12
_ilk, _son = ({re.findall(r"\w+", x["A"] if x["yapan_once"] else x["A"])[0] for x in HAK[B]["rol"]}, {re.sub(r"'.*", "", x["A"].split("dün ")[1]).split()[0] for x in HAK[B]["rol"]})
assert (len(_ilk), len(_son), _ilk & _son) == (12, 12, set())
assert all(ters2(m, "Y2", "D") == 48 for m in MS) and ters2(B, "Y2", "Y1") == 48
assert (round(rast_dogru(B), 1), sum(RAST_KAZANC[B]) / 20) == (32.9, 1.9)
assert [sum((v["yalniz"] == 1) and R[m][i] != 1 for i, v in HAK[m]["analoji"].items()) for m in MS][0] == 2
assert rel["q47"] == {"c44": 2, "c36": 1} and P[0][B]["q47"]["top_ids"][0] == "c44" and "c36" not in P[0][B]["q47"]["top_ids"][:10] and round(_ndcg(B, "q47"), 2) == 0.76
