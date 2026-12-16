import json
import sys
from pathlib import Path
from statistics import mean

base = Path(__file__).resolve().parent
root = base.parents[2]
source = json.loads((root / "data/test_data_v4.json").read_text())["tasks"]
morph = {
    r["id"]
    for r in source["vector_arithmetic"]["analogies"]
    if r["category"].startswith("morfoloji_")
}
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "olcum"
for path in sorted(folder.glob("*.json")):
    scores = json.loads(path.read_text())
    old = json.loads((root / "results/2026-12-12_sample_v4" / path.name).read_text())[
        "task_results"
    ]
    ref = {r["id"]: r["rank"] for r in old[3]["item_scores"]}
    neg = [r for r in scores if r["id"].startswith("n")]
    ana = [r for r in scores if r["id"].startswith("a")]
    assert len(neg) == 40 and len(ana) == 79
    print(
        path.stem,
        "zıt ort.",
        round(mean(r["zıt"] for r in neg), 5),
        "eski",
        round(old[2]["metrics"]["subtask_breakdown"]["negation"]["avg_similarity"], 5),
    )
    print(
        "Eşik, A, B, iki yön, eşitlik, orijinal zıttan yakın",
        sum(r["zıt"] < 0.5 for r in neg),
        sum(r["aa"] > r["ab"] for r in neg),
        sum(r["bb"] > r["ba"] for r in neg),
        sum(r["aa"] > r["ab"] and r["bb"] > r["ba"] for r in neg),
        sum((r["aa"] == r["ab"]) + (r["bb"] == r["ba"]) for r in neg),
        sum((r["aa"] > r["zıt"]) + (r["bb"] > r["zıt"]) for r in neg),
    )
    print("n22", neg[22])
    print("sıra farkı", sum(r["abc"] != ref[r["id"]] for r in ana))
    for g in (True, False):
        rows = [r for r in ana if (r["id"] in morph) == g]
        print(
            len(rows),
            "ilk1, ilk5, MRR",
            [
                (
                    sum(r[k] == 1 for r in rows),
                    sum(r[k] <= 5 for r in rows),
                    round(mean(1 / r[k] for r in rows), 3),
                )
                for k in ["c", "abc"]
            ],
        )
