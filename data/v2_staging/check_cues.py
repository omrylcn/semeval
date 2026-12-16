"""Shortcut checks for the v2 sample set.

A good item can only be solved by understanding meaning. These checks run
trivial rules that do not understand meaning; if a rule predicts the answer
well above chance, the set leaks a shortcut.

Usage:
    .venv/bin/python -I data/v2_staging/check_cues.py [path/to/test_data.json]

Exit code 1 if any acceptance criterion fails.
"""

import difflib
import json
import math
import re
import sys
from collections import Counter

PATH = sys.argv[1] if len(sys.argv) > 1 else "data/test_data_v2.json"
data = json.load(open(PATH, encoding="utf-8"))
tasks = data["tasks"]
failures = []


def tr_lower(text):
    # Python's str.lower() turns "İ" into "i" + combining dot and "I" into
    # "i"; Turkish needs "İ" -> "i" and "I" -> "ı".
    return text.replace("İ", "i").replace("I", "ı").lower()


def tokens(text):
    return re.findall(r"\w+", tr_lower(text))


def overlap(a, b):
    ta, tb = set(tokens(a)), set(tokens(b))
    return len(ta & tb) / max(1, len(ta | tb))


def has_digit(text):
    return bool(re.search(r"\d", text))


def rule_accuracy(items, pick_positive):
    """Share of items where the rule picks the positive as closer to anchor."""
    hits = [pick_positive(t) for t in items]
    hits = [h for h in hits if h is not None]
    return (sum(hits) / len(hits) if hits else float("nan")), len(hits)


def check(name, acc, n, limit, enforce=True):
    # A rule is a leak if it beats chance by a margin larger than sampling noise.
    ok = acc <= limit
    if enforce:
        status = "OK " if ok else "LEAK"
    else:
        status = "info"
    print(f"  [{status}] {name}: {acc:.2f} (n={n}, limit {limit:.2f})")
    if enforce and not ok:
        failures.append(f"{name} = {acc:.2f} > {limit:.2f}")


# ---------------------------------------------------------------- triplets
trip = tasks["semantic_similarity"]["triplets"]
hard = [t for t in trip if t.get("difficulty") == "zor"]
print(f"Triplets: {len(trip)} total, {len(hard)} hard")


def lexical(t):
    po, ne = overlap(t["anchor"], t["positive"]), overlap(t["anchor"], t["negative"])
    return None if po == ne else po > ne


def char_ratio(a, b):
    return difflib.SequenceMatcher(None, tr_lower(a), tr_lower(b)).ratio()


def char_ngram_cos(a, b, n=3):
    def grams(text):
        text = " " + tr_lower(text) + " "
        return Counter(text[i : i + n] for i in range(len(text) - n + 1))

    ga, gb = grams(a), grams(b)
    dot = sum(ga[k] * gb[k] for k in ga)
    norm = math.sqrt(sum(v * v for v in ga.values()) * sum(v * v for v in gb.values()))
    return dot / norm if norm else 0.0


def similarity_rule(sim):
    """Rule: the candidate more similar to the anchor is the positive."""

    def rule(t):
        sp, sn = sim(t["anchor"], t["positive"]), sim(t["anchor"], t["negative"])
        return None if sp == sn else sp > sn

    return rule


char_seq = similarity_rule(char_ratio)
char_3gram = similarity_rule(char_ngram_cos)


def length(t):
    dp = abs(len(t["positive"]) - len(t["anchor"]))
    dn = abs(len(t["negative"]) - len(t["anchor"]))
    return None if dp == dn else dp < dn


def digit_style(t):
    # Positive is "the one whose digit usage matches the anchor"
    a, p, n = (has_digit(t[k]) for k in ("anchor", "positive", "negative"))
    if p == n:
        return None
    return p == a


# Policy: the rules are enforced on hard items only. Easy and medium items are
# meant to be solvable from surface overlap (the negative is about another
# topic or fact); they are reported for information and analysed separately
# by difficulty, so their cues do not distort the hard-item measurement.
for label, items in [("hard", hard), ("all", trip)]:
    enforce = label == "hard"
    print(f" {label} triplets{'' if enforce else ' (info only; easy/medium cues are by design)'}:")
    # 0.5 is chance. A rule leaks if it is right (or reliably wrong, which is
    # the same shortcut reversed) far more often than chance. Allowed band:
    # two standard errors around 0.5, and at least +/-0.15 for small n.
    for rule_name, rule in [
        ("word overlap", lexical),
        ("character sequence similarity", char_seq),
        ("character 3-gram similarity", char_3gram),
        ("length difference", length),
        ("digit style", digit_style),
    ]:
        acc, n = rule_accuracy(items, rule)
        if n == 0:
            print(f"  [ -- ] {rule_name}: no decisive items")
            continue
        band = max(2 * math.sqrt(0.25 / n), 0.15)
        strength = max(acc, 1 - acc)
        check(f"{label}: {rule_name} (rule acc {acc:.2f})", strength, n, 0.5 + band, enforce)

    # Combined rule: decide only where overlap and length agree.
    def combined(t):
        a, b = lexical(t), length(t)
        return a if (a is not None and a == b) else None

    acc, n = rule_accuracy(items, combined)
    if n:
        band = max(2 * math.sqrt(0.25 / n), 0.15)
        check(f"{label}: overlap+length agree (rule acc {acc:.2f})", max(acc, 1 - acc), n, 0.5 + band, enforce)

# ------------------------------------------------- learned shortcut probe
# The rule list above only covers cues someone thought of. This probe looks
# for any combination of surface features: a simple classifier sees only
# surface measurements of (anchor, candidate A) and (anchor, candidate B)
# and must guess which candidate is the positive. If it beats chance under
# cross-validation, the hard items leak a shortcut, even one nobody named.


def surface_features(anchor, cand):
    ta, tc = tokens(anchor), tokens(cand)
    sa, sc = set(ta), set(tc)
    la, lc = tr_lower(anchor), tr_lower(cand)
    prefix = 0
    for x, y in zip(la, lc):
        if x != y:
            break
        prefix += 1
    suffix = 0
    for x, y in zip(reversed(la), reversed(lc)):
        if x != y:
            break
        suffix += 1
    return [
        overlap(anchor, cand),
        len(sa & sc) / max(1, len(sa)),
        len(sc - sa),
        char_ratio(anchor, cand),
        char_ngram_cos(anchor, cand, 2),
        char_ngram_cos(anchor, cand, 3),
        char_ngram_cos(anchor, cand, 4),
        abs(len(cand) - len(anchor)) / max(1, len(anchor)),
        abs(len(tc) - len(ta)),
        float(has_digit(cand) == has_digit(anchor)),
        float(has_digit(cand)),
        prefix / max(1, len(la)),
        suffix / max(1, len(la)),
        float(tc[:1] == ta[:1]),
        float(tc[-1:] == ta[-1:]),
        sum(1 for w in tc if w in ("değil", "yok", "hiç", "hiçbir")),
        cand.count(","),
    ]


def learned_probe(items, repeats=20):
    try:
        import numpy as np
        from sklearn.linear_model import LogisticRegression
        from sklearn.model_selection import cross_val_score
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
    except ImportError:
        print("  [ -- ] learned probe skipped: scikit-learn not installed")
        return None
    rng = np.random.default_rng(0)
    scores = []
    for _ in range(repeats):
        X, y = [], []
        for t in items:
            fp = surface_features(t["anchor"], t["positive"])
            fn = surface_features(t["anchor"], t["negative"])
            # Random order so the label is not tied to position.
            if rng.random() < 0.5:
                X.append(np.subtract(fp, fn)); y.append(1)
            else:
                X.append(np.subtract(fn, fp)); y.append(0)
        model = make_pipeline(StandardScaler(), LogisticRegression(C=0.5, max_iter=2000))
        folds = min(5, max(2, min(sum(y), len(y) - sum(y))))
        scores.append(cross_val_score(model, np.array(X), np.array(y), cv=folds).mean())
    return float(np.mean(scores))


acc = learned_probe(hard)
if acc is not None:
    n = len(hard)
    limit = 0.5 + max(2 * math.sqrt(0.25 / n), 0.10)
    check(f"hard: learned surface-feature probe (CV accuracy {acc:.2f})", max(acc, 1 - acc), n, limit)

neg_words = Counter()
negation_tokens = ("değil", "yok", "hiç")
for t in hard:
    for k in ("positive", "negative"):
        for w in negation_tokens:
            if w in tokens(t[k]):
                neg_words[(k, w)] += 1
print(f"  negation words in hard items (field, word): {dict(neg_words)}")

# ---------------------------------------------------------------- retrieval
ir = tasks["information_retrieval"]
corpus, queries, qrels = ir["corpus"], ir["queries"], ir["relevant_docs"]
print(f"\nRetrieval: {len(queries)} queries, {len(corpus)} documents")
labels_per_query = [len(v) for v in qrels.values()]
print(f"  labelled docs per query: min {min(labels_per_query)}, max {max(labels_per_query)}")
labelled = {d for v in qrels.values() for d in v}
hard_negs = ir.get("hard_negatives") or {}
conflicts = [(q, d) for q, docs in hard_negs.items() for d in docs if d in qrels.get(q, {})]
if conflicts:
    print(f"  [FAIL] documents marked both relevant and hard negative: {conflicts}")
    failures.append(f"{len(conflicts)} relevant documents also listed as hard negatives")
else:
    print("  [OK ] no document is both relevant and a hard negative")
print(f"  documents with no label for any query: {len(corpus) - len(labelled)}")

# BM25 baseline (no stemming)
doc_ids = list(corpus)
doc_toks = [tokens(corpus[d]) for d in doc_ids]
avgdl = sum(map(len, doc_toks)) / len(doc_toks)
df = Counter(w for toks in doc_toks for w in set(toks))
N = len(doc_toks)


def bm25(query, k1=1.5, b=0.75):
    q = tokens(query)
    scores = []
    for toks in doc_toks:
        tf = Counter(toks)
        s = 0.0
        for w in q:
            if w not in tf:
                continue
            idf = math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
            s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(toks) / avgdl))
        scores.append(s)
    return scores


def ndcg10(ranked, rel):
    dcg = sum(rel.get(d, 0) / math.log2(i + 2) for i, d in enumerate(ranked[:10]))
    ideal = sorted(rel.values(), reverse=True)
    idcg = sum(r / math.log2(i + 2) for i, r in enumerate(ideal[:10]))
    return dcg / idcg if idcg else 0.0


vals = []
for qid, qtext in queries.items():
    s = bm25(qtext)
    ranked = [doc_ids[i] for i in sorted(range(N), key=lambda i: -s[i])]
    vals.append(ndcg10(ranked, qrels.get(qid, {})))
bm = sum(vals) / len(vals)
print(f"  BM25 nDCG@10: {bm:.3f}")
if bm > 0.60:
    failures.append(f"BM25 nDCG@10 = {bm:.3f} > 0.60 (retrieval too easy)")

print()
if failures:
    print("FAILED:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("All shortcut checks passed.")
