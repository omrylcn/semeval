"""Verify the review ledgers and export a field-by-field v3 to v4 comparison."""

import csv
import json
import runpy
import sys
from pathlib import Path

stage = Path(__file__).resolve().parent
builder = runpy.run_path(str(stage / "build_v4.py"))
old = builder["read"](builder["SOURCE"])["tasks"]
new = builder["read"](builder["TARGET"])["tasks"]
docs = stage.parents[1] / "docs" / "v4"


def ledger(name):
    with (docs / name).open(encoding="utf-8") as f:
        return builder["unique"](
            [(r["id"], r) for r in csv.DictReader(f, delimiter="\t")]
        )


def display(v):
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)


def fields(x):
    return x if isinstance(x, dict) else {"document": x}


main = ledger("KAYITLAR.tsv")
pairs = ledger("ILISKILER.tsv")
diff = []
seen = set()
for part, task in builder["PARTS"].items():
    before, after = [builder["index"](part, t[task]) for t in (old, new)]
    for line in (stage / f"{part}_review.jsonl").read_text().splitlines():
        decision = json.loads(line)
        key = decision["id"]
        assert key not in seen
        seen.add(key)
        row = main[key]
        assert (
            row["karar"] == decision["decision"]
            and row["gerekce"] == decision["reason"]
        )
        a, b = fields(before[key]), fields(after[key])
        assert (a != b) == (row["karar"] == "fix")
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k):
                diff.append(
                    [
                        key,
                        row["tur"],
                        row["grup"],
                        k,
                        display(a.get(k)),
                        display(b.get(k)),
                        row["gerekce"],
                    ]
                )
assert len(seen) == len(main) == 712 and len(pairs) == 1076
ir = new["information_retrieval"]
extra = builder["unique"](
    [
        (r["id"], r)
        for p in stage.glob("extra*.jsonl")
        for r in map(json.loads, p.read_text().splitlines())
    ]
)
assert len(extra) == 729
original = old["information_retrieval"]
registered = {
    f"{q}/{c}"
    for q in original["queries"]
    for c in [*original["relevant_docs"][q], *original["hard_negatives"][q]]
}
assert len(registered) == 347 and pairs.keys() == registered | extra.keys()
for k, row in pairs.items():
    q, c = row["sorgu"], row["belge"]
    assert k == f"{q}/{c}" and c in ir["corpus"] and row["aciklama"].strip()
    assert int(row["v4_puan"]) == ir["relevant_docs"][q].get(c, 0)
    if k in extra:
        assert (
            extra[k]["grade"] == int(row["v4_puan"])
            and extra[k]["reason"] == row["aciklama"]
        )
print(len({r[0] for r in diff}), "IDs,", len(diff), "changed fields")
with Path(sys.argv[1]).open("x", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter="\t", lineterminator="\n")
    writer.writerow(["id", "tur", "grup", "alan", "v3", "v4", "gerekce"])
    writer.writerows(diff)
