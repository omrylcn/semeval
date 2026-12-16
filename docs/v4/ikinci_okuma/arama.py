"""Query, corpus and label swaps plus a diagnostic date masking run."""

import csv
import io
import json
import re
import runpy
import sys
from contextlib import redirect_stdout
from itertools import permutations
from pathlib import Path
from statistics import mean

base = Path(__file__).resolve().parent
root = base.parents[2]
model = sys.argv[1]
out = Path(sys.argv[2])
out.mkdir(exist_ok=True)


def source(n):
    return root / f"data/test_data_v{n}.json"


ir = {
    n: json.loads(source(n).read_text())["tasks"]["information_retrieval"]
    for n in (3, 4)
}
queries = {v: ir[v]["queries"] for v in ir}
qids = list(queries[4])
dates = [k for k in qids if "17 Nisan 2024" in queries[4][k]]
assert dates == ["q1", "q3", "q4", "q5", "q9"]
queries[5] = {
    k: re.sub("17 Nisan 2024(?:'te)?(?: tarihli)? ", "", q)
    for k, q in queries[4].items()
}
queries[6] = {**queries[4], "q3": queries[3]["q3"]}
if model != "BM25":
    from sentence_transformers import util

    from semeval.core.model_profiles import load_encoder

    enc = load_encoder(model, device="cuda")

    def encode(rows, role):
        return enc.encode(
            list(rows.values()),
            role=role,
            convert_to_tensor=True,
            show_progress_bar=False,
            batch_size=8 if model.startswith("qwen") else 32,
        )

    vectors = {v: encode(q, "query") for v, q in queries.items()}
scores = {}
for d in (3, 4):
    sys.argv = ["check_cues", str(source(d))]
    with redirect_stdout(io.StringIO()):
        ref = runpy.run_path(str(root / "data/v2_staging/check_cues.py"))
    ids = ref["doc_ids"]
    if model != "BM25":
        docs = encode(ir[d]["corpus"], "document")
    for s in [3, 4] if d == 3 else [3, 4, 5, 6]:
        if model == "BM25":
            ranks = []
            for q in queries[s].values():
                sim = ref["bm25"](q)
                ranks.append(
                    [
                        ids[i]
                        for i in sorted(range(len(ids)), key=lambda i: -sim[i])[:10]
                    ]
                )
        else:
            ranks = [
                [ids[r["corpus_id"]] for r in hits]
                for hits in util.semantic_search(vectors[s], docs, top_k=10)
            ]
        for label in [3, 4] if s < 5 else [4]:
            scores[s, d, label] = {
                k: ref["ndcg10"](rank, ir[label]["relevant_docs"][k])
                for k, rank in zip(qids, ranks)
            }
    if model == "BM25":
        assert abs(mean(scores[d, d, d].values()) - ref["bm"]) < 1e-8
    else:
        prior = json.loads(
            (root / f"results/2026-12-12_sample_v{d}/{model}.json").read_text()
        )["task_results"][0]["item_scores"]
        print(
            "max query delta",
            d,
            max(abs(scores[d, d, d][r["id"]] - r["ndcg@10"]) for r in prior),
        )


def contributions(q):
    parts = [0.0] * 3
    for order in permutations(range(3)):
        v = [3] * 3
        for i in order:
            prev = scores[tuple(v)][q]
            v[i] = 4
            parts[i] += (scores[tuple(v)][q] - prev) / 6
    return parts


columns = sorted(scores)
with (out / (model + ".tsv")).open("w") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(
        ["id", *["".join(map(str, c)) for c in columns], "sorgu", "belge", "etiket"]
    )
    for k in qids:
        w.writerow([k, *[scores[c][k] for c in columns], *contributions(k)])
print(
    model,
    [round(mean(scores[c].values()), 4) for c in columns],
    [round(mean(contributions(k)[i] for k in qids), 4) for i in range(3)],
)
