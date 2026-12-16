import csv
import hashlib
import json
import runpy
import shutil
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

root = Path(sys.argv[1])
out = Path(sys.argv[2])
source = Path("data/test_data_v4.json")
tasks4 = json.loads(source.read_text())["tasks"]
lookup = tasks4["information_retrieval"]


def one(row, k):
    a = row["anchor"].split()
    b = row[k].split()
    return len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1


trip = {x["id"]: x for x in tasks4["semantic_similarity"]["triplets"]}
pool = set()
assert (
    hashlib.sha256(Path("data/test_data_v4.json").read_bytes()).hexdigest()
    == "e3a35653e82df91d45aa2f5c629adb4cd4739d6fcb5c812db79f9f350e84dd5d"
)


def ci(seq):
    a = np.array(list(seq), float)
    r = np.random.default_rng(20261212)
    vals = r.choice(a, (20000, len(a))).mean(axis=1)
    return [float(a.mean()), *np.quantile(vals, [0.025, 0.975]).tolist()]


def hit(xs, field):
    return f"{sum(bool(x[field]) for x in xs)}/{len(xs)}"


summary = {}
files = {}
paired = {}
for path in sorted(root.glob("*.json")):
    if path.name == "summary.json":
        continue
    data = json.loads(path.read_text())
    m = data["metadata"]["model"]
    assert data["metadata"]["version"] == "4.0"
    assert (
        m in {"bilge-1b", "ytu-cosmos-e5-large", "bge-m3", "qwen3-emb-0.6b"}
        and m not in files
    )
    files[m] = path
    tasks = data["task_results"]
    assert all(t["status"] == "success" for t in tasks)
    i, s, r, a = tasks
    ir, ss, aa = [t["item_scores"] for t in [i, s, a]]
    assert (len(ir), len(ss), len(aa), r["metrics"]["total_pairs"]) == (
        48,
        160,
        79,
        120,
    )
    hard = [x for x in ss if x["difficulty"] == "zor"]
    assert all(x["correct"] == (x["pos_sim"] > x["neg_sim"]) for x in hard)
    paired[m] = {
        "ndcg10": {x["id"]: x["ndcg@10"] for x in ir},
        "hard": {x["id"]: int(x["correct"]) for x in hard},
    }
    z = summary[m] = {
        "status": {t["task_name"]: t["status"] for t in tasks},
        "ndcg10": ci(x["ndcg@10"] for x in ir),
        "recall10": ci(x["recall@10"] for x in ir),
    }
    for diff in ["kolay", "orta", "zor"]:
        z["trip_" + diff] = ci(x["correct"] for x in ss if x["difficulty"] == diff)
    z["zor_sub"] = {
        c: hit([x for x in hard if x["category"] == c], "correct")
        for c in sorted({x["category"] for x in hard})
    }
    z["analogy_mrr"] = ci(1 / x["rank"] for x in aa)
    for key, flag in [("morph", True), ("sem", False)]:
        temp = [x for x in aa if x["category"].startswith("morfoloji_") == flag]
        z["analogy_top1_" + key] = f"{sum(x['rank'] == 1 for x in temp)}/{len(temp)}"
    z["rob_avg_sim"] = {
        k: round(v["avg_similarity"], 3)
        for k, v in r["metrics"]["subtask_breakdown"].items()
    }
    assert {x["id"] for x in ir} == lookup["queries"].keys()
    assert {x["id"] for x in ss} == trip.keys()
    for x in ir:
        assert (
            len(set(x["top_ids"])) == 10
            and set(x["top_ids"]) <= lookup["corpus"].keys()
        )
        pool.update((x["id"], cid) for cid in x["top_ids"])
    z["mrr10"] = ci(x["mrr@10"] for x in ir)
    z["full_top1"] = ci(
        lookup["relevant_docs"][x["id"]].get(x["top_ids"][0]) == 2 for x in ir
    )
    domains = lookup["query_domains"]
    z["ndcg10_by_domain"] = {
        d: ci(x["ndcg@10"] for x in ir if domains[x["id"]] == d)
        for d in sorted(set(domains.values()))
    }
    z["macro_ndcg"] = float(np.mean([v[0] for v in z["ndcg10_by_domain"].values()]))
    z["ties"] = sum(x["pos_sim"] == x["neg_sim"] for x in ss)
    z["topics"] = {
        d: hit([x for x in ss if x["subcategory"] == d], "correct")
        for d in sorted({x["subcategory"] for x in ss})
    }
    for key, flag in [("single_pos", True), ("other_pos", False)]:
        z[key] = hit(
            [x for x in hard if one(trip[x["id"]], "positive") == flag], "correct"
        )
    z["single_both"] = hit(
        [
            x
            for x in hard
            if all(one(trip[x["id"]], k) for k in ("positive", "negative"))
        ],
        "correct",
    )
    z["analogy_accuracy"] = a["metrics"]["top_k_accuracy"]
    z["rob_success"] = {
        k: v["success_rate"] for k, v in r["metrics"]["subtask_breakdown"].items()
    }
    assert np.allclose(
        [z["ndcg10"][0], z["trip_zor"][0], z["analogy_mrr"][0]],
        [
            i["metrics"]["cosine-NDCG@10"],
            s["metrics"]["difficulty_breakdown"]["zor"]["accuracy"],
            a["metrics"]["mrr"],
        ],
    )
    print(m, hit(hard, "correct"), z["single_pos"], z["other_pos"], z["zor_sub"])
assert len(summary) == 4
out.mkdir(exist_ok=False)
for m, path in files.items():
    shutil.copyfile(path, out / (m + ".json"))
(out / "summary.json").write_text(
    json.dumps(summary, indent=1, ensure_ascii=False) + "\n"
)

with open("docs/v4/ILISKILER.tsv", encoding="utf-8") as f:
    previous = {(r["sorgu"], r["belge"]) for r in csv.DictReader(f, delimiter="\t")}
assert len(previous) == 1076
sys.argv = ["data/v2_staging/check_cues.py", str(source)]
legacy = runpy.run_path(sys.argv[0])
for qid, q in lookup["queries"].items():
    scores = legacy["bm25"](q)
    pool.update(
        (qid, legacy["doc_ids"][i])
        for i in sorted(range(len(scores)), key=lambda i: -scores[i])[:10]
    )
new = pool - previous
print(len(pool), "unique pairs,", len(new), "new")
with (out / "next_review.tsv").open("w", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter="\t", lineterminator="\n")
    writer.writerow(["sorgu_id", "belge_id", "sorgu", "belge"])
    for q, c in sorted(new, key=lambda t: (int(t[0][1:]), int(t[1][1:]))):
        writer.writerow([q, c, lookup["queries"][q], lookup["corpus"][c]])

with (out / "paired.tsv").open("w", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter="\t", lineterminator="\n")
    writer.writerow(
        ["ilk", "ikinci", "olcut", "n", "ilk_eksi_ikinci", "alt_95", "ust_95"]
    )
    for a, b in combinations(
        ["bilge-1b", "ytu-cosmos-e5-large", "bge-m3", "qwen3-emb-0.6b"], 2
    ):
        for metric in ("ndcg10", "hard"):
            left, right = paired[a][metric], paired[b][metric]
            assert left.keys() == right.keys()
            writer.writerow(
                [a, b, metric, len(left), *ci(left[k] - right[k] for k in sorted(left))]
            )
