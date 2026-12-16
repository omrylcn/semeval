"""Build the offline blind review, the private answer key and the change ledger."""

import csv
import hashlib
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent
seed = 20261212
rng = random.Random(seed)


def read(version):
    return json.loads((DATA / f"test_data_{version}.json").read_text())["tasks"]


old = read("v4")
source = DATA / "test_data_v4_1.json"
digest = hashlib.sha256(source.read_bytes()).hexdigest()
tasks = read("v4_1")
ir, ss, lr, va = tasks.values()


def index(groups):
    r, s, rob, v = groups.values()
    return {
        **{
            k: {
                "query": q,
                "grades": r["relevant_docs"][k],
                "negatives": r["hard_negatives"][k],
            }
            for k, q in r["queries"].items()
        },
        **{k: {"text": x} for k, x in r["corpus"].items()},
        **{
            x["id"]: x
            for items in [
                s["triplets"],
                rob["morphology"],
                rob["negation"],
                rob["typo"],
                v["analogies"],
            ]
            for x in items
        },
    }


before, after = index(old), index(tasks)
assert before.keys() == after.keys() and len(before) == 712


def display(x):
    return x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)


with (HERE / "degisiklikler.tsv").open("w") as f:
    out = csv.writer(f, delimiter="\t", lineterminator="\n")
    out.writerow(["kimlik", "alan", "v4", "v4.1"])
    for k, a in before.items():
        b = after[k]
        for field in sorted(a.keys() | b.keys()):
            if a.get(field) != b.get(field):
                out.writerow([k, field, display(a.get(field)), display(b.get(field))])
print("changed IDs", sum(before[k] != after[k] for k in before))
items = []
key = {}


def add(k, group, texts, answer):
    ident = hashlib.sha256(f"{seed}/{digest}/{k}".encode()).hexdigest()[:12]
    assert ident not in key
    items.append({"key": ident, "group": group, "texts": texts})
    key[ident] = {"id": k, "answer": answer}


def triple(k, g, a, p, n):
    flip = rng.choice([True, False])
    add(k, g, [a, n, p] if flip else [a, p, n], "B" if flip else "A")


for t in ss["triplets"]:
    triple(t["id"], "Anlam", t["anchor"], t["positive"], t["negative"])
for r in lr["morphology"]:
    triple(r["id"], "Biçimbilim", r["original"], r["modified"], r["contrast"])
for r in lr["negation"]:
    triple(r["id"] + "/A", "Karşıtlık", r["sentence1"], r["rewrite1"], r["rewrite2"])
    triple(r["id"] + "/B", "Karşıtlık", r["sentence2"], r["rewrite2"], r["rewrite1"])
for r in lr["typo"]:
    add(r["id"], "Yazım", [r["correct"], r["typo"]], r["type"])
for r in va["analogies"]:
    add(r["id"], "Analoji", [r["b"], r["a"], r["c"]], r["d"])
previous = [read("v3")["information_retrieval"], old["information_retrieval"]]
for k, q in ir["queries"].items():
    grades = ir["relevant_docs"][k]
    shortlist = set(grades)
    for v in previous:
        shortlist.update(v["relevant_docs"][k])
    # Include all period distractors and one additional near miss when possible.
    shortlist.update(
        set(ir["hard_negatives"][k]) - set(previous[-1]["hard_negatives"][k])
    )
    if k in ("q9", "q10"):
        shortlist.add({"q9": "c175", "q10": "c177"}[k])
    more = sorted(set(ir["hard_negatives"][k]) - shortlist)
    if more:
        shortlist.add(rng.choice(more))
    for c in sorted(shortlist):
        add(f"{k}/{c}", "Arama", [q, ir["corpus"][c]], grades.get(c, 0))
rng.shuffle(items)
assert all(
    any(x["id"] == f"{q}/{c}" for x in key.values())
    for q, c in [("q9", "c175"), ("q10", "c177")]
)
print(len(items), "review screens")
(HERE / "anahtar.json").write_text(
    json.dumps(
        {"sha256": digest, "seed": seed, "items": key}, ensure_ascii=False, indent=2
    )
    + "\n"
)
html = (
    (HERE / "sayfa.html.in")
    .read_text()
    .replace("__HASH__", digest)
    .replace("__ITEMS__", json.dumps(items, ensure_ascii=False).replace("</", "<\\/"))
)
(HERE / "etiketleme.html").write_text(html)
