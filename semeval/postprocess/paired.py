"""Paired comparison of saved evaluation results.

Every saved result keeps one record per test item (``item_scores``). Two
models are compared on the same items: how many items only model A gets
right, how many only model B, and the exact McNemar test on those two
counts. Each model's rate also gets a 95% Wilson interval.

What "correct" means per task:

- semantic_similarity, linguistic_robustness: the item's ``correct`` field
  (positive scored above negative). Robustness items are split by their
  ``group`` (morphology, negation, typo). The typo group compares a cosine
  with a fixed threshold and is marked legacy.
- vector_arithmetic: the expected word is ranked first (``rank == 1``).
- information_retrieval: a grade-2 (full answer) document is ranked first.
  Newer files store this per query (``correct``, ``first_full_rank``).
  Older files only store ``top_ids``; for them pass the test data file so
  the grade of the first document can be looked up.
"""

import hashlib
import json
import math
import warnings
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

FULL_GRADE = 2
LEGACY_SECTIONS = {"linguistic_robustness/typo"}
NOTES = [
    "Wilson intervals treat items as independent. Items of one family (for "
    "example both directions of a negation pair) are not, so the intervals "
    "are somewhat too narrow.",
    "McNemar p values are exact two-sided binomial tests on the discordant "
    "items, not adjusted for multiple comparisons.",
]


class ComparisonError(ValueError):
    """Results cannot be compared item by item."""


def wilson_interval(k: int, n: int, z: float = 1.959964) -> Tuple[float, float]:
    """95% Wilson score interval for k successes out of n."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    lo = 0.0 if k == 0 else max(0.0, centre - half)
    hi = 1.0 if k == n else min(1.0, centre + half)
    return (lo, hi)


def mcnemar_exact(only_a: int, only_b: int) -> float:
    """Exact two-sided McNemar p value from the two discordant counts."""
    n = only_a + only_b
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(min(only_a, only_b) + 1))
    return min(1.0, 2 * tail / 2**n)


def load_run(path: str) -> Dict[str, Any]:
    """Read a saved result file (``EvaluationResult.save``) as plain data."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or "task_results" not in data:
        raise ComparisonError(f"{path} is not a saved evaluation result")
    return data


def relevance_grades(data_path: str) -> Dict[str, Dict[str, int]]:
    """Retrieval grades (query id -> {doc id: grade}) from a test data file."""
    with open(data_path, encoding="utf-8") as f:
        data = json.load(f)
    task = data.get("tasks", {}).get("information_retrieval") or {}
    return task.get("relevant_docs", {})


def _retrieval_correct(item: Dict[str, Any], grades) -> Optional[bool]:
    if "correct" in item:
        return bool(item["correct"])
    if grades is None or not item.get("top_ids"):
        return None
    return grades.get(item["id"], {}).get(item["top_ids"][0], 0) == FULL_GRADE


def item_outcomes(
    task: Dict[str, Any], grades: Optional[Dict[str, Dict[str, int]]] = None
) -> Optional[Dict[str, Dict[str, bool]]]:
    """Section name -> {item id: correct} for one saved task result.

    Returns ``None`` for an older retrieval result when no grades are given.
    """
    name = task["task_name"]
    sections: Dict[str, Dict[str, bool]] = {}
    for item in task.get("item_scores") or []:
        if name == "information_retrieval":
            ok = _retrieval_correct(item, grades)
            if ok is None:
                return None
        elif name == "vector_arithmetic":
            ok = item["correct"] if "correct" in item else item.get("rank") == 1
        else:
            ok = item["correct"]
        section = f"{name}/{item['group']}" if item.get("group") else name
        ids = sections.setdefault(section, {})
        if item["id"] in ids:
            raise ComparisonError(f"{section}: duplicate item id '{item['id']}'")
        ids[item["id"]] = bool(ok)
    return sections


def run_labels(runs: Dict[str, Dict[str, Any]]) -> Dict[str, str]:
    """Display label per run key: the model name; if names repeat, the file
    name; if those repeat too, the key itself."""
    names = {
        key: run.get("metadata", {}).get("model") or key for key, run in runs.items()
    }
    if len(set(names.values())) == len(names):
        return names
    stems = {key: Path(key).stem for key in runs}
    if len(set(stems.values())) == len(stems):
        return stems
    return {key: key for key in runs}


def _warn(messages: List[str], text: str) -> None:
    messages.append(text)
    warnings.warn(text, stacklevel=3)


def _check_data(
    runs, labels, data_path, messages
) -> Optional[Dict[str, Dict[str, int]]]:
    """Fail on differing data hashes; return retrieval grades if a file is given."""
    hashes = {
        labels[key]: (run.get("metadata", {}).get("run") or {}).get("data_sha256")
        for key, run in runs.items()
    }
    missing = [label for label, h in hashes.items() if not h]
    if missing:
        _warn(
            messages,
            f"No run record or data hash in {', '.join(missing)} (older result file): the test "
            "data could not be checked; items are matched on ids only.",
        )
    known = {h for h in hashes.values() if h}
    if len(known) > 1:
        detail = ", ".join(f"{label}={h[:12]}" for label, h in hashes.items() if h)
        raise ComparisonError(f"Results come from different test data files: {detail}")
    if data_path is None:
        return None
    digest = hashlib.sha256(Path(data_path).read_bytes()).hexdigest()
    if known and digest not in known:
        raise ComparisonError(
            f"{data_path} (sha256 {digest[:12]}) is not the data these results "
            f"were produced from ({next(iter(known))[:12]})"
        )
    return relevance_grades(data_path)


def compare_runs(
    runs: Dict[str, Dict[str, Any]], data_path: Optional[str] = None
) -> Dict[str, Any]:
    """Compare two or more saved results item by item.

    Parameters
    ----------
    runs : dict
        Key (for example the file path) -> loaded result (:func:`load_run`).
    data_path : str, optional
        Test data file. Needed only for retrieval in older result files; when
        given, it must match the data hash stored in the results.

    Returns
    -------
    dict
        ``models``, ``sections`` (per task or task/group: each model's
        correct count, rate and Wilson interval, and each pair's discordant
        counts and McNemar p), ``warnings`` and ``notes``.

    Raises
    ------
    ComparisonError
        Different data hashes, different item ids, or a data file that does
        not match the results.
    """
    if len(runs) < 2:
        raise ComparisonError("Need at least two results to compare")
    labels = run_labels(runs)
    messages: List[str] = []
    grades = _check_data(runs, labels, data_path, messages)

    tasks = {
        labels[key]: {t["task_name"]: t for t in run["task_results"]}
        for key, run in runs.items()
    }
    names = list(dict.fromkeys(n for by_name in tasks.values() for n in by_name))
    sections = []
    for task_name in names:
        absent = [label for label, by_name in tasks.items() if task_name not in by_name]
        failed = [
            label
            for label, by_name in tasks.items()
            if task_name in by_name and by_name[task_name]["status"] != "success"
        ]
        if absent or failed:
            _warn(
                messages,
                f"{task_name} skipped: missing in {absent or '-'}, failed in {failed or '-'}",
            )
            continue
        outcomes = {
            label: item_outcomes(by_name[task_name], grades)
            for label, by_name in tasks.items()
        }
        if any(o is None for o in outcomes.values()):
            _warn(
                messages,
                f"{task_name} skipped: an older result has no per-query 'correct'; "
                "pass the test data file to look up relevance grades.",
            )
            continue
        section_names = list(dict.fromkeys(s for o in outcomes.values() for s in o))
        for section in section_names:
            sections.append(_compare_section(section, outcomes))
    return {
        "models": list(labels.values()),
        "sections": sections,
        "warnings": messages,
        "notes": NOTES,
    }


def _compare_section(section: str, outcomes: Dict[str, Dict[str, Dict[str, bool]]]):
    per_model = {label: o.get(section, {}) for label, o in outcomes.items()}
    labels = list(per_model)
    first = per_model[labels[0]]
    for label in labels[1:]:
        ids = per_model[label]
        if set(ids) != set(first):
            only_first = sorted(set(first) - set(ids))
            only_other = sorted(set(ids) - set(first))
            raise ComparisonError(
                f"{section}: item ids differ between {labels[0]} and {label} "
                f"({len(only_first)} only in {labels[0]}, e.g. {only_first[:3]}; "
                f"{len(only_other)} only in {label}, e.g. {only_other[:3]})"
            )
    n = len(first)
    models = {}
    for label, ids in per_model.items():
        k = sum(ids.values())
        lo, hi = wilson_interval(k, n)
        models[label] = {
            "correct": k,
            "n": n,
            "rate": k / n if n else 0.0,
            "ci95": [lo, hi],
        }
    pairs = []
    for a, b in combinations(labels, 2):
        oa, ob = per_model[a], per_model[b]
        only_a = sum(oa[i] and not ob[i] for i in first)
        only_b = sum(ob[i] and not oa[i] for i in first)
        both = sum(oa[i] and ob[i] for i in first)
        pairs.append(
            {
                "a": a,
                "b": b,
                "only_a": only_a,
                "only_b": only_b,
                "both": both,
                "neither": n - only_a - only_b - both,
                "mcnemar_p": mcnemar_exact(only_a, only_b),
            }
        )
    return {
        "section": section,
        "legacy_threshold": section in LEGACY_SECTIONS,
        "n": n,
        "models": models,
        "pairs": pairs,
    }


def comparison_blocks(comparison: Dict[str, Any]) -> List[tuple]:
    """Document blocks (see :mod:`semeval.postprocess.report`) for a comparison."""
    blocks: List[tuple] = [("h", 2, "Paired comparison")]
    if comparison["warnings"]:
        blocks.append(("list", [f"Warning: {w}" for w in comparison["warnings"]]))
    for sec in comparison["sections"]:
        title = sec["section"] + (
            " (legacy fixed threshold)" if sec["legacy_threshold"] else ""
        )
        blocks.append(("h", 3, f"{title}, {sec['n']} items"))
        blocks.append(
            (
                "table",
                ["Model", "Correct", "Rate", "95% Wilson interval"],
                [
                    [
                        m,
                        f"{s['correct']}/{s['n']}",
                        f"{s['rate']:.3f}",
                        f"{s['ci95'][0]:.3f} to {s['ci95'][1]:.3f}",
                    ]
                    for m, s in sec["models"].items()
                ],
            )
        )
        blocks.append(
            (
                "table",
                [
                    "A",
                    "B",
                    "Only A correct",
                    "Only B correct",
                    "Both",
                    "Neither",
                    "McNemar p (exact)",
                ],
                [
                    [
                        p["a"],
                        p["b"],
                        p["only_a"],
                        p["only_b"],
                        p["both"],
                        p["neither"],
                        f"{p['mcnemar_p']:.4g}",
                    ]
                    for p in sec["pairs"]
                ],
            )
        )
    blocks.append(("h", 3, "Notes"))
    blocks.append(
        (
            "list",
            comparison["notes"]
            + [
                "Retrieval: correct means a grade-2 (full answer) document is ranked first."
            ],
        )
    )
    return blocks
