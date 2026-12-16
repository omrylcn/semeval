"""Rebuild the v4 pilot from the four editor outputs, retaining the v3 ID map."""

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent
SOURCE = DATA / "test_data_v3.json"
TARGET = DATA / "test_data_v4.json"
PARTS = {
    "ir": "information_retrieval",
    "sim": "semantic_similarity",
    "rob": "linguistic_robustness",
    "ana": "vector_arithmetic",
}
DIGEST = "59b531175b17d7eea6e92991a769cf5c7c6e86045617f806ee7bd5f847af6334"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Repeated JSON key")
    return obj


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def index(part, task):
    if part == "ir":
        rows = list(task["corpus"].items())
        for q, text in task["queries"].items():
            rows.append(
                (
                    q,
                    {
                        "query": text,
                        "domain": task["query_domains"][q],
                        "grades": task["relevant_docs"][q],
                        "distractors": task["hard_negatives"][q],
                    },
                )
            )
    else:
        fields = {
            "sim": ["triplets"],
            "ana": ["analogies"],
            "rob": ["morphology", "typo", "negation"],
        }[part]
        rows = [(r["id"], r) for key in fields for r in task[key]]
    return unique(rows)


def merge():
    require(sha256(SOURCE.read_bytes()).hexdigest() == DIGEST, "v3 hash changed")
    out = read(SOURCE)
    meta = out["metadata"]
    meta.update(
        version="4.0",
        created_date="2026-12-12",
        description="Turkish multi-task embedding pilot. Item-level revision of synthetic v3 data. Not independently human validated.",
    )
    for part, key in PARTS.items():
        src = out["tasks"][key]
        new = read(HERE / (part + ".json"))
        require(set(src) == set(new), f"{key}: changed task fields")
        for k in ("name", "enabled", "config"):
            require(new[k] == src[k], f"{key}: changed {k}")
        old_items, new_items = index(part, src), index(part, new)
        require(set(old_items) == set(new_items), f"{key}: changed IDs")
        if part == "ir":
            new["corpus"] = {i: new["corpus"][i] for i in src["corpus"]}
            for k in ("queries", "relevant_docs", "query_domains", "hard_negatives"):
                require(new[k].keys() == src["queries"].keys(), k)
                new[k] = {i: new[k][i] for i in src["queries"]}
        else:
            for k in src:
                if not isinstance(src[k], list):
                    continue
                require({x["id"] for x in src[k]} == {x["id"] for x in new[k]}, k)
                new[k] = [new_items[x["id"]] for x in src[k]]
        logs = [
            json.loads(s, object_pairs_hook=unique)
            for s in (HERE / (part + "_review.jsonl"))
            .read_text(encoding="utf-8")
            .splitlines()
            if s.strip()
        ]
        checks = unique([(r["id"], r) for r in logs])
        require(checks.keys() == old_items.keys(), f"{key}: incomplete decisions")
        counts = Counter()
        for ident, before in old_items.items():
            decision = "fix" if before != new_items[ident] else "keep"
            require(
                checks[ident]["decision"] == decision, f"{ident}: expected {decision}"
            )
            require(bool(checks[ident]["reason"].strip()), f"{ident}: missing reason")
            counts[decision] += 1
        print(part, dict(counts))
        out["tasks"][key] = new
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Compare with existing release"
    )
    parser.add_argument("--output", type=Path, default=TARGET)
    args = parser.parse_args()
    payload = (json.dumps(merge(), ensure_ascii=False, indent=2) + "\n").encode()
    if args.check:
        require(args.output.read_bytes() == payload, "Output differs from staged data")
    else:
        with args.output.open("xb") as output:
            output.write(payload)
    print(sha256(payload).hexdigest(), args.output)
