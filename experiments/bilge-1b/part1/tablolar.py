"""Madde düzeyindeki bütün kararları tablolar/ klasörüne CSV olarak yazar. Model çalıştırmaz."""
import csv
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path[:0] = [str(BURASI / "rapor"), str(BURASI)]
import veri as V  # noqa: E402
from analiz_ek import Uzay, harf, hepsi, yaziyla  # noqa: E402

CIKTI = BURASI / "tablolar"


def yaz(ad, satir):
    with (CIKTI / ad).open("w", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(satir[0]))
        w.writeheader()
        w.writerows(satir)
    print(ad, len(satir))


def main():
    CIKTI.mkdir(exist_ok=True)
    g = lambda x: round(x, 6)  # noqa: E731
    yaz("retrieval.csv", [dict(query=q, metin=V.IR["queries"][q], alan=V.IR["query_domains"][q], tam=" ".join(c for c, v in V.rel[q].items() if v == 2),
                               kismi=" ".join(c for c, v in V.rel[q].items() if v == 1),
                               **{f"{m}_sira": V.sira[m][q] for m in V.MS}, **{f"{m}_ndcg10": g(V._ndcg(m, q)) for m in V.MS},
                               **{f"{m}_ilk10": " ".join(V.P[0][m][q]["top_ids"]) for m in V.MS}) for q in V.rel])
    yaz("triplet.csv", [dict(id=i, zorluk=t["difficulty"], tur=t["category"], anchor=t["anchor"], positive=t["positive"], negative=t["negative"],
                             rol_grubu=i in V.kim if t["difficulty"] == "zor" else "", harf_positive=g(harf(t["anchor"], t["positive"])), harf_negative=g(harf(t["anchor"], t["negative"])),
                             **{f"{m}_{k}": g(V.P[1][m][i][f"{k}_sim"]) for m in V.MS for k in ("pos", "neg")}) for i, t in V.uclu.items()])
    yaz("morfoloji.csv", [dict(id=i, tur=t["category"], kaynak=t["original"], dogru=t["modified"], yanlis=t["contrast"], tekil_cogul=i in V.COGUL,
                               **{f"{m}_{k}": g(V.P[2][m][i][f"{k}_sim"]) for m in V.MS for k in ("pos", "neg")}) for i, t in V.morf.items()])
    yaz("karsitlik.csv", [dict(id=f"{i}/{d}", tur=t["type"], kaynak=t["sentence1" if d == "A" else "sentence2"], dogru=t["rewrite1" if d == "A" else "rewrite2"], yanlis=t["rewrite2" if d == "A" else "rewrite1"],
                               **{f"{m}_{k}": g(V.P[2][m][f"{i}/{d}"][f"{k}_sim"]) for m in V.MS for k in ("pos", "neg")}) for i, t in V.karsit.items() for d in "AB"])
    yaz("yazim.csv", [dict(id=t["id"], tur=t["type"], dogru=t["correct"], hatali=t["typo"], **{m: g(V.P[2][m][t["id"]]["similarity"]) for m in V.MS}) for t in V.LR["typo"]])
    yaz("analogy.csv", [dict(id=i, tur=t["category"], a=t["a"], b=t["b"], c=t["c"], beklenen=t["d"],
                             **{f"{m}_{k}": v for m in V.MS for k, v in (("sira", V.R[m][i]), ("ilk", V.P[3][m][i]["top1"]), ("yalniz_son_sozcuk_sira", V.HAK[m]["analoji"][i]["yalniz"]))}) for i, t in V.ana.items()])
    H = hepsi()
    yaz("ek_ucluler.csv", [dict(id=t["id"], test=ad, anchor=t["anchor"], positive=t["positive"], negative=t["negative"], harf_positive=g(harf(t["anchor"], t["positive"])), harf_negative=g(harf(t["anchor"], t["negative"])),
                                **{f"{m}_{k}": g(H[m]["uclu"][ad][n][k[0]]) for m in V.MS for k in ("pos", "neg")}) for ad, u in H[V.B]["uclu"].items() for n, t in enumerate(u)])
    yaz("iliskiler.csv", [dict(model=m, iliski=k, **{a: (g(b) if isinstance(b, float) else b) for a, b in v.items()}) for m in V.MS for k, v in H[m]["iliski"].items()])
    yaz("toplama.csv", [dict(model=m, **t) for m in V.MS for t in H[m]["mat"]["toplama"]])
    u = Uzay(V.B)
    r, y = [str(n) for n in range(101)], [yaziyla(n) for n in range(101)]
    yaz("sayilar.csv", [dict(sayi=n, yazi=y[n], bilge_rakamdan_yazi=u.sirala(u.v[r[n]], y)[0], bilge_yazidan_rakam=u.sirala(u.v[y[n]], r)[0]) for n in range(101)])
    ij = [(i, j) for i in range(1, 101) for j in range(i + 1, 101)]
    yaz("sayi_farklari.csv", [dict(fark=d, cift=len(v), rakamla=g(sum(a for a, _ in v) / len(v)), yaziyla=g(sum(b for _, b in v) / len(v)))
                              for d in range(1, 100) for v in [[(a, b) for (i, j), a, b in zip(ij, H[V.B]["mat"]["ben"]["rakam"], H[V.B]["mat"]["ben"]["yazi"]) if j - i == d]]])
    yaz("rol_deneyi.csv", [dict(id=x["id"], fiil=x["fiil"], yapan_once=x["yapan_once"], kaynak=x["kaynak"], **{k: x[k] for k in "ABCDZY"},
                                **{f"{m}_{k}": g(V.HAK[m]["rol"][n]["skor"][k]) for m in V.MS for k in "ABCDZY"}) for n, x in enumerate(V.HAK[V.B]["rol"])])

    yaz("sayi_yakinlik.csv", [dict(model=m, bicim=b, uzak=d, hedef=h, yakin_aday=p, uzak_aday=q, dogru=k) for m in V.MS for (b, d), v in H[m]["onluk"].items() for h, p, q, k in v])
    ad = ["retrieval", "triplet", "morfoloji", "karsitlik", "analogy"]
    yaz("mcnemar.csv", [dict(gorev=ad[k], rakip=m, yalniz_bilge=V.esli(k, m)[0], yalniz_rakip=V.esli(k, m)[1], p=g(V.esli(k, m)[2]), holm_p=g(V.HOLM[k, m])) for k in range(5) for m in V.MS[1:]])
    yaz("ters_iliski_deneyi.csv", [dict(id=x["id"], **{k: x[k] for k in ("kaynak", "D", "Y1", "Y2")}, **{f"{m}_{k}": g(V.HAK2[m]["ters"][n]["skor"][k]) for m in V.MS for k in ("D", "Y1", "Y2")}) for n, x in enumerate(V.HAK2[V.B]["ters"])])


if __name__ == "__main__":
    main()
