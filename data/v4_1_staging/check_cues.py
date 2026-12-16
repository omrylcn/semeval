"""Run the unchanged legacy probes on each scored group, plus BM25 drift."""

import contextlib
import csv
import io
import json
import runpy
import sys
import tempfile
from difflib import SequenceMatcher
from pathlib import Path

from semeval.core.schemas import LinguisticRobustnessData

data = Path(__file__).resolve().parents[1]
candidate = Path(sys.argv[1]) if len(sys.argv) > 1 else data / "test_data_v4_1.json"
baseline = Path(sys.argv[2]) if len(sys.argv) > 2 else data / "test_data_v4.json"


def read(path):
    return json.loads(path.read_text())


def legacy(path):
    stream = io.StringIO()
    argv = sys.argv
    try:
        sys.argv = ["check_cues.py", str(path)]
        with contextlib.redirect_stdout(stream):
            g = runpy.run_path(str(data / "v2_staging/check_cues.py"))
    except SystemExit:
        print(stream.getvalue())
        raise
    finally:
        sys.argv = argv
    if g["acc"] is None or "probe skipped" in stream.getvalue():
        raise ValueError("scikit-learn is required")
    return g


def drift(before, after):
    diff = after - before
    print(f"BM25 {before:.4f} -> {after:.4f} ({diff:+.4f})")
    if diff >= 0.05:
        print(
            "WARNING: BM25 increased by >= 0.05. Inspect query, corpus and label changes."
        )


def bm25_comparison(before, after):
    """Vary queries, labels and corpus in that order, with identical BM25 code."""
    drift(before["bm"], after["bm"])
    if (
        before["queries"].keys() != after["queries"].keys()
        or before["corpus"].keys() != after["corpus"].keys()
    ):
        return
    scores = [[], []]
    for key, query in after["queries"].items():
        values = before["bm25"](query)
        ranked = [
            before["doc_ids"][i]
            for i in sorted(range(len(values)), key=lambda i: -values[i])
        ]
        for entries, version in zip(scores, (before, after)):
            entries.append(before["ndcg10"](ranked, version["qrels"].get(key, {})))
    steps = [before["bm"], *(sum(v) / len(v) for v in scores), after["bm"]]
    print(
        "BM25 cumulative (base, queries, labels, corpus):",
        " -> ".join(f"{s:.4f}" for s in steps),
    )


def family_probe(rows, features):
    """Keep both directions in one fold. Diagnostic only, in addition to legacy CV."""
    import numpy as np
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import GroupKFold, cross_val_score
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    groups = [r["id"].rsplit("/", 1)[0] for r in rows]
    diffs = np.array(
        [
            np.subtract(
                features(x["anchor"], x["positive"]),
                features(x["anchor"], x["negative"]),
            )
            for x in rows
        ]
    )
    rng = np.random.default_rng(0)
    scores = []
    for _ in range(20):
        signs = rng.choice([-1, 1], len(rows))
        model = make_pipeline(
            StandardScaler(), LogisticRegression(C=0.5, max_iter=2000)
        )
        scores.extend(
            cross_val_score(
                model, diffs * signs[:, None], signs, groups=groups, cv=GroupKFold(5)
            )
        )
    return float(np.mean(scores))


def original_experiment(sim):
    v4 = read(data / "test_data_v4.json")["tasks"]["linguistic_robustness"]["negation"]
    with (data.parent / "docs/v4/ikinci_okuma/eslenik.tsv").open() as f:
        old = {r[0]: r[1:] for r in list(csv.reader(f, delimiter="\t"))[1:]}
    counts = [0, 0]
    for r in v4:
        a, b = r["sentence1"], r["sentence2"]
        p, q = old[r["id"]]
        for anchor, opposite, good, bad in [(a, b, p, q), (b, a, q, p)]:
            counts[0] += sim(anchor, good) < sim(anchor, opposite)
            counts[1] += sim(anchor, good) < sim(anchor, bad)
    print(
        "V4 less similar, original vs rewritten opposite:",
        counts,
        "out of",
        2 * len(v4),
    )


def check():
    g = legacy(candidate)
    bm25_comparison(legacy(baseline), g)
    obj = read(candidate)
    lr = LinguisticRobustnessData.model_validate(obj["tasks"]["linguistic_robustness"])
    groups = lr.relative_triplets()
    old = runpy.run_path(str(data / "v4_staging/check_v4.py"))
    print(
        "V4 checker uses analogy terms only. Expanded vocabulary is tested separately below."
    )
    if not old["check"](candidate):
        raise ValueError("v4 checks")
    if obj["metadata"]["version"] == "4.1":
        assert {k: len(v) for k, v in groups.items()} == {
            "morphology": 40,
            "negation": 80,
        }
    results = {"semantic": g}
    with tempfile.TemporaryDirectory() as tmp:
        for name, rows in groups.items():
            items = [x.model_dump() for x in rows]
            obj["tasks"]["semantic_similarity"]["triplets"] = items
            path = Path(tmp) / (name + ".json")
            path.write_text(json.dumps(obj, ensure_ascii=False))
            results[name] = legacy(path)
            for split in [str.split, old["words"]]:
                if not old["rule"](
                    name + " single " + split.__name__,
                    items,
                    lambda a, b, split=split: old["one"](a, b, split),
                    True,
                ):
                    raise ValueError("one-word cue")
    for name, r in results.items():
        print(name, "CV", round(r["acc"], 5))
        for rule in (
            "lexical",
            "char_seq",
            "char_3gram",
            "length",
            "digit_style",
            "combined",
        ):
            acc, n = r["rule_accuracy"](r["hard"], r[rule])
            print(" ", rule, f"{acc:.3f} ({n})" if n else "0 decisions")
    if "negation" in results:
        original_experiment(g["char_ratio"])
        n = results["negation"]["hard"]
        print("Negation grouped CV", round(family_probe(n, g["surface_features"]), 4))
        print(
            "V4.1 less similar:",
            sum(g["char_seq"](x) is False for x in n),
            "out of",
            len(n),
        )
    va = obj["tasks"]["vector_arithmetic"]
    cfg = va["config"]
    vocab = {x[k] for x in va["analogies"] for k in "abcd"}
    if cfg["vocabulary_expansion"] and "extra_candidates" in cfg["vocabulary_sources"]:
        extra = cfg["extra_candidates"]
        assert (
            len(extra) == len(set(extra))
            and not vocab.intersection(extra)
            and all(s.strip() for s in extra)
        )
        vocab.update(extra)
    ranks = []
    for row in va["analogies"]:
        if not row["category"].startswith("morfoloji_"):
            continue
        scores = {
            s: SequenceMatcher(None, row["c"], s, autojunk=False).ratio()
            for s in vocab - {row[k] for k in "abc"}
        }
        ranks.append(sum(v >= scores[row["d"]] for v in scores.values()))
    print(
        "actual vocabulary",
        len(vocab),
        "strict char top1",
        ranks.count(1),
        "top5",
        sum(r <= 5 for r in ranks),
        "out of",
        len(ranks),
    )
    print("All checks passed.")


if __name__ == "__main__":
    check()
