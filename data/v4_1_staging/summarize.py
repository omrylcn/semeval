"""Validate four evaluation runs and archive item scores beside a compact summary."""

import hashlib
import json
import math
import shutil
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/test_data_v4_1.json"
MODELS = ["bilge-1b", "ytu-cosmos-e5-large", "bge-m3", "qwen3-emb-0.6b"]


def summarize(run):
    assert run["metadata"]["version"] == "4.1"
    tasks = run["task_results"]
    assert all(t["status"] == "success" for t in tasks)
    assert [len(t["item_scores"]) for t in tasks] == [48, 160, 120, 79]
    assert all(
        len({r["id"] for r in t["item_scores"]}) == len(t["item_scores"]) for t in tasks
    )
    assert tasks[3]["metadata"]["vocabulary_size"] == 379
    ir, ss, lr, va = [t["item_scores"] for t in tasks]
    hard = [r for r in ss if r["difficulty"] == "zor"]
    suffixes = [r for r in va if r["category"].startswith("morfoloji_")]
    assert len(hard) == 72 and len(suffixes) == 20
    assert all(
        math.isfinite(r["margin"]) and r["correct"] == (r["pos_sim"] > r["neg_sim"])
        for r in lr + ss
    )
    result = {
        "ndcg10": mean(r["ndcg@10"] for r in ir),
        "recall10": mean(r["recall@10"] for r in ir),
        "full_at_1": sum(r["ndcg@1"] == 1 for r in ir),
        "first_not_full": {r["id"]: r["top_ids"][0] for r in ir if r["ndcg@1"] < 1},
        "hard_correct": sum(r["correct"] for r in hard),
        "hard_misses": [r["id"] for r in hard if not r["correct"]],
        "typo_legacy": tasks[2]["metrics"]["typo"]["success_rate"],
        "analogy_mrr": mean(1 / r["rank"] for r in va),
        "analogy_top1": sum(r["rank"] == 1 for r in va),
        "affix_top1": sum(r["rank"] == 1 for r in suffixes),
        "affix_top5": sum(r["rank"] <= 5 for r in suffixes),
    }
    assert math.isclose(result["ndcg10"], tasks[0]["metrics"]["cosine-NDCG@10"])
    assert math.isclose(result["analogy_mrr"], tasks[3]["metrics"]["mrr"])
    for group, directions in [("morphology", 1), ("negation", 2)]:
        rows = [r for r in lr if r["group"] == group]
        families = {r["family"] for r in rows}
        assert len(families) == 40
        assert all(sum(r["family"] == k for r in rows) == directions for k in families)
        misses = [r for r in rows if not r["correct"]]
        correct = len(rows) - len(misses)
        complete = len(families) - len({r["family"] for r in misses})
        stats = tasks[2]["metrics"]["relative"][group]
        assert math.isclose(correct / len(rows), stats["accuracy"])
        assert math.isclose(complete / len(families), stats["family_accuracy"])
        result[group] = {
            "correct": correct,
            "complete": complete,
            "ties": stats["ties"],
            "misses": [r["id"] for r in misses],
        }
    return result


def main(src, out):
    paths, results = {}, {}
    for path in src.glob("*.json"):
        run = json.loads(path.read_text())
        if "task_results" not in run:
            continue
        name = run["metadata"]["model"]
        assert name in MODELS and name not in paths
        paths[name] = path
        results[name] = summarize(run)
    assert set(paths) == set(MODELS), paths
    out.mkdir(parents=True, exist_ok=True)
    summary = {
        "sha256": hashlib.sha256(DATA.read_bytes()).hexdigest(),
        "models": results,
    }
    (out / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
    )
    for name in MODELS:
        if paths[name].resolve() != (out / f"{name}.json").resolve():
            shutil.copyfile(paths[name], out / f"{name}.json")
        r = results[name]
        print(
            f"| {name} | {r['ndcg10']:.3f} | {r['full_at_1']} | {r['hard_correct']} | "
            f"{r['morphology']['complete']} | {r['negation']['complete']} | {r['negation']['correct']} | "
            f"{r['analogy_mrr']:.3f} | {r['affix_top1']} |"
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
