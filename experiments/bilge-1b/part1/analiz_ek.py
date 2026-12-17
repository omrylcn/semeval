"""4. görev eklerinin sayıları: ilişki, deyim, mecaz, ölçü, mantık ve matematik. Kayıtlı vektörleri okur."""
import json
import sys
from collections import Counter
from math import log
from pathlib import Path

import numpy as np

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI))
from calistir import yaziyla  # noqa: E402

MODELLER = ["bilge-1b", "ytu-cosmos-e5-large", "bge-m3", "qwen3-emb-0.6b"]
EK = json.loads((BURASI / "veri" / "bilgi_mantik_v1.json").read_text())


def harf(a, b):
    """Üçlü harf örtüşmesi (Dice), yazılışça benzerlik."""
    def g(s):
        s = " " + s.replace("İ", "i").replace("I", "ı").lower() + " "
        return Counter(s[i:i + 3] for i in range(len(s) - 2))
    a, b = g(a), g(b)
    return 2 * sum((a & b).values()) / (sum(a.values()) + sum(b.values()))


def spearman(x, y):
    """Eşitlikleri ortalama sırayla işler."""
    def r(v):
        _, ters, adet = np.unique(v, return_inverse=True, return_counts=True)
        return (np.cumsum(adet) - (adet - 1) / 2)[ters]
    return float(np.corrcoef(r(np.asarray(x)), r(np.asarray(y)))[0, 1])


class Uzay:
    def __init__(self, ad):
        d = np.load(BURASI / "sonuc" / f"{ad}_ek.npz")
        v = d["vektor"].astype(np.float64)
        v /= np.linalg.norm(v, axis=1, keepdims=True)
        self.v = dict(zip(d["metin"].tolist(), v))

    def __call__(self, a, b):
        return float(self.v[a] @ self.v[b])

    def sirala(self, hedef, adaylar):
        m = np.stack([self.v[x] for x in adaylar])
        return [adaylar[i] for i in np.argsort(-(m @ hedef), kind="stable")]


def ucluler(s):
    out = {}
    for ad, u in EK["uclu"].items():
        out[ad] = [dict(t, p=s(t["anchor"], t["positive"]), n=s(t["anchor"], t["negative"])) for t in u]
        for t in out[ad]:
            t["dogru"] = t["p"] > t["n"]
    return out


def iliskiler(s):
    """Her ilişkide 12 çiftten 132 soru. Vektörle, yalnız c ile ve fark vektörlerinin paralelliği."""
    sozluk = sorted({w for c in EK["iliski"].values() for x in c for w in x})
    out = {}
    for ad, c in EK["iliski"].items():
        vek = yal = 0
        for i, (a, b) in enumerate(c):
            for j, (x, y) in enumerate(c):
                if i == j:
                    continue
                aday = [w for w in sozluk if w not in (a, b, x)]
                vek += s.sirala(s.v[b] - s.v[a] + s.v[x], aday)[0] == y
                yal += s.sirala(s.v[x], aday)[0] == y
        A, Z = (np.stack([s.v[t[k]] for t in c]) for k in (0, 1))

        def paralel(kayma):
            f = np.roll(Z, -kayma, axis=0) - A
            f /= np.linalg.norm(f, axis=1, keepdims=True)
            return float((f @ f.T)[np.triu_indices(len(c), 1)].mean())
        karisik = [paralel(k) for k in range(1, len(c))]
        out[ad] = dict(n=len(c) * (len(c) - 1), vektor=vek, yalniz=yal, paralel=paralel(0), karisik=float(np.mean(karisik)), karisik_en=max(karisik))
    return out


def disarida(s, ad):
    """Her çift sırayla çıkarılınca ilişki vektörünün net kazancı: (en az, en çok)."""
    sozluk = sorted({w for c in EK["iliski"].values() for x in c for w in x})
    c = EK["iliski"][ad]
    net = np.zeros((12, 12))
    for i, (a, b) in enumerate(c):
        for j, (x, y) in enumerate(c):
            if i != j:
                aday = [w for w in sozluk if w not in (a, b, x)]
                net[i, j] = int(s.sirala(s.v[b] - s.v[a] + s.v[x], aday)[0] == y) - int(s.sirala(s.v[x], aday)[0] == y)
    kalan = [net.sum() - net[k].sum() - net[:, k].sum() for k in range(12)]
    return int(min(kalan)), int(max(kalan))


def matematik(s):
    sonuc = [str(n) for n in range(1, 21)]
    top = []
    for a in range(1, 10):
        for b in range(1, 10):
            r = s.sirala(s.v[f"{a} + {b}"], sonuc)
            top.append(dict(a=a, b=b, ilk=r[0], sira=r.index(str(a + b)) + 1))
    ciftler = [(a, b) for a in range(1, 10) for b in range(1, a)]
    rakam, yazi = [str(n) for n in range(101)], [yaziyla(n) for n in range(101)]
    r2y = [s.sirala(s.v[r], yazi)[0] == y for r, y in zip(rakam, yazi)]
    y2r = [s.sirala(s.v[y], rakam)[0] for y in yazi]
    ij = [(i, j) for i in range(1, 101) for j in range(i + 1, 101)]
    ben = {k: [s(d[i], d[j]) for i, j in ij] for k, d in (("rakam", rakam), ("yazi", yazi))}
    yakin = [-abs(log(i) - log(j)) for i, j in ij]
    bicim = {"rakam": [harf(rakam[i], rakam[j]) for i, j in ij], "yazi": [harf(yazi[i], yazi[j]) for i, j in ij]}
    return dict(
        toplama=top,
        ilk=sum(t["sira"] == 1 for t in top), ilk3=sum(t["sira"] <= 3 for t in top),
        kendi=sum(t["ilk"] in (str(t["a"]), str(t["b"])) for t in top),
        topla_yer=float(np.mean([s(f"{a} + {b}", f"{b} + {a}") for a, b in ciftler])),
        cikar_yer=float(np.mean([s(f"{a} - {b}", f"{b} - {a}") for a, b in ciftler])),
        topla_komsu=float(np.mean([s(f"{a} + {b}", f"{a} + {b % 9 + 1}") for a, b in ciftler])),
        ayni_toplam=float(np.mean([s(f"{a} + {b}", f"{c} + {a + b - c}") for a, b in ciftler for c in range(1, 10) if c not in (a, b) and 1 <= a + b - c <= 9 and a + b - c != c])),
        baska_toplam=float(np.mean([s(f"{a} + {b}", f"{c} + {d}") for a, b in ciftler for c in range(1, 10) for d in range(1, 10) if c != d and not {a, b} & {c, d} and c + d != a + b])),
        rakamdan_yazi=sum(r2y), yazidan_rakam=sum(x == r for x, r in zip(y2r, rakam)),
        yazi_yanlis=[(y, x) for y, x, r in zip(yazi, y2r, rakam) if x != r],
        buyukluk={k: spearman(v, yakin) for k, v in ben.items()},
        bicim={k: spearman(v, yakin) for k, v in bicim.items()},
        ben=ben,
    )


def ayni_onluk(s):
    """İki aday da hedefle aynı onlukta: 1 uzaktaki, d uzaktakinden yakın mı? Onlar basamağı ipucu vermez.

    Hedef 11-89. Sonu sıfır olan sayılar dışarıda. (biçim, d) -> [(hedef, yakın aday, uzak aday, doğru mu)].
    """
    out = {}
    for ad, yaz in (("rakam", str), ("yazi", yaziyla)):
        for d in (2, 3, 4, 5):
            out[ad, d] = [(h, h + y, h + y * d, s(yaz(h), yaz(h + y)) > s(yaz(h), yaz(h + y * d)))
                          for h in range(11, 90) for y in (1, -1) if h % 10 and 1 <= h % 10 + y * d <= 9]
    return out


def hepsi():
    cikti = {}
    for ad in MODELLER:
        s = Uzay(ad)
        cikti[ad] = dict(uclu=ucluler(s), iliski=iliskiler(s), mat=matematik(s), onluk=ayni_onluk(s))
    return cikti


YUZEY = {ad: (sum(harf(t["anchor"], t["positive"]) > harf(t["anchor"], t["negative"]) for t in u), len(u)) for ad, u in EK["uclu"].items()}

if __name__ == "__main__":
    h = hepsi()
    print("yazılış kuralı", YUZEY)
    for ad, d in h.items():
        print("\n##", ad)
        print({k: f"{sum(t['dogru'] for t in u)}/{len(u)}" for k, u in d["uclu"].items()})
        for k, r in d["iliski"].items():
            print(f"  {k:22s} vektör {r['vektor']:3d} yalnız-c {r['yalniz']:3d} /{r['n']}  paralel {r['paralel']:.2f} karışık {r['karisik']:.2f} (en çok {r['karisik_en']:.2f})")
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in d["mat"].items() if k not in ("toplama", "ben")})
    print("\nBilge yanlışları")
    for k, u in h["bilge-1b"]["uclu"].items():
        for t in u:
            if not t["dogru"]:
                print(" ", t["id"], round(t["p"], 3), round(t["n"], 3), "|", t["anchor"], "|", t["positive"], "|", t["negative"], "|", "".join("+" if h[m]["uclu"][k][int(t["id"][-2:]) - 1]["dogru"] else "-" for m in MODELLER))
    print([(t["a"], t["b"], t["ilk"], t["sira"]) for t in h["bilge-1b"]["mat"]["toplama"]][:81])
