"""Additional v4 checks. Run alongside the unchanged v2_staging/check_cues.py."""

import json
import math
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path

DATA = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), "Duplicate JSON key")
    return dict(pairs)


def norm(s):
    require(isinstance(s, str) and s.strip(), f"Missing text: {s!r}")
    return " ".join(
        unicodedata.normalize("NFC", s)
        .replace("İ", "i")
        .replace("I", "ı")
        .lower()
        .split()
    )


def words(s):
    return re.findall(r"\w+", norm(s))


def one(a, b, split):
    x, y = split(a), split(b)
    return len(x) == len(y) and sum(i != j for i, j in zip(x, y)) == 1


def rule(name, items, score, gate=False):
    hits = []
    for row in items:
        p, n = [score(row["anchor"], row[k]) for k in ("positive", "negative")]
        if p != n:
            hits.append(int(p > n))
    count = len(hits)
    limit = 0.5 + max(1 / math.sqrt(count), 0.15) if count else 1.0
    strength = max(sum(hits), count - sum(hits)) / count if count else None
    ok = strength is None or strength <= limit
    mark = ("OK" if ok else "FAIL") if gate else "info"
    print(
        f"{mark} {name}: {sum(hits)}/{count}, ties={len(items) - count}, "
        f"stronger={strength if count else 'n/a'}, limit={limit:.3f}"
    )
    return ok


def analogy_baseline(rows):
    vocab = {row[k] for row in rows for k in "abcd"}
    strict = tied = top5 = total = 0
    for row in rows:
        a, b, c, d = (row[k] for k in "abcd")
        require(len(set(map(norm, [a, b, c, d]))) == 4, row["id"])
        if not row["category"].startswith("morfoloji_"):
            continue
        total += 1
        pool = vocab - {a, b, c}
        scores = {s: SequenceMatcher(None, c, s, autojunk=False).ratio() for s in pool}
        worst = sum(v >= scores[d] for v in scores.values())
        strict += worst == 1
        tied += scores[d] == max(scores.values())
        top5 += worst <= 5
    print(
        f"info morphology, c-only: strict top1={strict}/{total}, including ties={tied}/{total}, "
        f"worst top5={top5}/{total}, vocabulary={len(vocab)}"
    )


def check(path):
    require(
        sha256((DATA / "v2_staging/check_cues.py").read_bytes()).hexdigest()
        == "8b99f9f2f57930d469fc6d85a30d55c43769e61a6edee500c7d9aa395f045b0f",
        "Changed legacy checker",
    )
    tasks = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)[
        "tasks"
    ]
    ir = tasks["information_retrieval"]
    docs, qs = ir["corpus"], ir["queries"]
    require(len(docs) == len({norm(d) for d in docs.values()}) == 305, "Corpus")
    require(len(qs) == len({norm(q) for q in qs.values()}) == 48, "Queries")
    for k in ("query_domains", "relevant_docs", "hard_negatives"):
        require(qs.keys() == ir[k].keys(), k)
    for q in qs:
        r, h = ir["relevant_docs"][q], ir["hard_negatives"][q]
        require(2 in r.values() and set(r.values()) <= {1, 2}, q)
        require(len(set(h)) == len(h) and set(h).isdisjoint(r), q)
        require((set(h) | set(r)) <= set(docs), q)
    sim = tasks["semantic_similarity"]["triplets"]
    require(
        Counter(x["difficulty"] for x in sim) == {"kolay": 32, "orta": 56, "zor": 72},
        "Difficulty",
    )
    hard = [x for x in sim if x["difficulty"] == "zor"]
    require(
        sorted(Counter(x["category"] for x in hard).values()) == [8] * 9,
        "Hard categories",
    )
    for r in sim:
        require(
            len({norm(r[f]) for f in ("anchor", "positive", "negative")}) == 3, r["id"]
        )
    ids = list(qs) + list(docs) + [x["id"] for x in sim]
    for key, x, y in (
        ("typo", "correct", "typo"),
        ("morphology", "original", "modified"),
        ("negation", "sentence1", "sentence2"),
    ):
        pairs = tasks["linguistic_robustness"][key]
        seen = set()
        for row in pairs:
            ids.append(row["id"])
            a, b = row[x], row[y]
            norm(a), norm(b)
            sig = tuple(sorted([a.strip(), b.strip()]))
            require(sig[0] != sig[1] and sig not in seen, row["id"])
            seen.add(sig)
        require(len(seen) == 40, key)
    ana = tasks["vector_arithmetic"]["analogies"]
    ids += [x["id"] for x in ana]
    require(len(ids) == len(set(ids)) == 712, "IDs")
    require(
        len({tuple(norm(x[k]) for k in "abc") for x in ana}) == 79, "Analogy prompts"
    )
    print("OK 712 IDs, links, grades, counts, distractors")
    gates = [
        rule(
            "one substitution " + label,
            hard,
            lambda a, b, split=split: one(a, b, split),
            True,
        )
        for label, split in (("whitespace", str.split), ("Turkish", words))
    ]
    rule(
        "preserves digit sequence",
        hard,
        lambda a, b: re.findall(r"\d+", a) == re.findall(r"\d+", b),
    )
    for cat in ("rol", "çatı"):
        sub = [x for x in hard if x["category"] == cat]
        rule(cat + " length", sub, lambda a, b: -abs(len(a) - len(b)))
        rule(cat + " one substitution", sub, lambda a, b: one(a, b, words))
    analogy_baseline(ana)
    return all(gates)


if __name__ == "__main__":
    raise SystemExit(
        0
        if check(Path(sys.argv[1]) if len(sys.argv) > 1 else DATA / "test_data_v4.json")
        else 1
    )
