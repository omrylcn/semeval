# SemEval

A small library and command-line tool for analysing text embedding models on
your own JSON test sets. It runs four tasks (retrieval, triplet similarity,
linguistic robustness, analogies), saves every per-item score together with a
record of how the run was produced, and compares saved runs item by item.

It is an analysis tool, not a leaderboard: reports state what was measured and
how uncertain it is. They do not grade models.

Status: alpha (version 0.1.0), developed and tested with Python 3.11.
License: MIT (see `LICENSE`).

## Experiments

Analyses made with this library, with data, notebook and saved scores, are in
[`experiments/`](experiments). First one: how Bilge-embedding-1B handles Turkish
([Part 1](experiments/bilge-1b/part1), in Turkish).

## Install

From a checkout of this repository:

```bash
uv sync                 # or: pip install -e .
semeval version
semeval info            # Python, PyTorch, CUDA/MPS availability
```

Model weights are downloaded by Hugging Face on first use, into the usual
Hugging Face cache.

## Evaluate a model by profile

A profile in `configs/models.yaml` fixes how a model is loaded: Hugging Face id,
pinned revision, dtype, maximum sequence length, `trust_remote_code`, and the
instruction prefix for each text role (`query`, `document`, `sts`). Using the
profile name gives the same prompts and settings on every run.

```bash
semeval eval --model bge-m3 --data data/test_data_v4_1.json --output results/
semeval eval -m bge-m3 -d data/test_data_v4_1.json --tasks ir,similarity --device cpu --batch-size 8
```

Profiles in this repository: `bilge-1b`, `bge-m3`, `ytu-cosmos-e5-large`,
`qwen3-emb-0.6b`. A profile `path` may point to a local folder (for example
`models/Bilge-embedding-1B`); when that folder is missing, the profile's
`hf_id` is loaded at its pinned `revision` instead. A wheel install carries a
copy of the profiles. Anything that is not a profile name is loaded as a
Hugging Face id or local path (`--encoder huggingface` for a plain
transformer with mean pooling).

`eval` exits with code 1 if any task fails. The batch size can also be set
with `SEMEVAL_MODEL__BATCH_SIZE` or `config.yaml` in the repository root
(another file via `CONFIG_PATH`); `--batch-size` wins. Default 32.

From Python:

```python
from semeval.core.model_profiles import load_encoder
from semeval.core.runner import TaskRunner

encoder = load_encoder("bge-m3", device="cpu")          # dtype="float32" to override
result = TaskRunner(encoder).run("data/test_data_v4_1.json")
result.save("results/bge-m3.json")

vectors = encoder.encode(["Bir cümle."], role="sts", convert_to_tensor=True)
```

Scores are computed in float32 even when a model runs in float16
(`semeval.metrics.similarity_metrics.cosine`).

## Compare saved runs

```bash
semeval compare results/bge-m3.json results/bilge-1b.json
semeval compare results/*.json --output comparison.md      # or .html, .json
```

No model is loaded. For each task, and for each pair of models, `compare`
prints how many items only A gets right and how many only B gets right, the
exact McNemar p value on those two counts, and a 95% Wilson interval for each
model's rate. "Correct" means:

| Task | Correct item |
| --- | --- |
| semantic_similarity | positive scored above negative |
| linguistic_robustness / morphology, negation | positive scored above negative (relative triplets) |
| linguistic_robustness / typo | cosine at or above a fixed threshold (legacy) |
| vector_arithmetic | expected word ranked first |
| information_retrieval | a grade-2 (full answer) document ranked first |

Items are matched on their ids. The command fails if the runs were made on
different data files (different `data_sha256`) or if the item ids differ.
Result files written before run records existed have no data hash; they are
compared on ids with a visible warning. Such older files also lack per-query
retrieval correctness; pass the test data with `--data` so the grade of the
first document can be looked up (it is checked against the stored hash when
there is one).

The Wilson intervals treat items as independent, which is optimistic for items
of one family (for example both directions of a negation pair). p values are
not adjusted for multiple comparisons.

## Reports

```bash
semeval report results/bge-m3.json                          # -> results/bge-m3.md
semeval report results/*.json --format html -o report.html
```

Markdown or a self-contained HTML page. Per run: how it was produced (path,
revision, dtype, device, prompts, package versions, data hash), the headline
metrics, and the per-item rate with its Wilson interval. With two or more
files the paired comparison is added.

## Output file

`semeval eval` (or `EvaluationResult.save`) writes one JSON file:

- `metadata`: the test file's metadata, `model`, `data_source`, and `run`:
  - `encoder`: encoder class, profile name, `path`, `revision`, `device`,
    `dtype`, `max_seq_length`, `prompts`
  - `data_sha256`, `batch_size`, `python`, `packages` (semeval, torch,
    transformers, sentence-transformers, numpy)
- `total_runtime`
- `task_results`: one entry per task with `task_name`, `status`,
  `error_message`, `metrics`, `runtime_seconds`, `metadata` and
  `item_scores`, one record per item:
  - information_retrieval: `id`, `top_ids`, `top_scores`, `top_grades` (top
    10), `first_full_rank` (rank of the first grade-2 document in the whole
    corpus, `null` if the query has none), `correct`, and per-query
    NDCG/MRR/precision/recall at each cutoff and MAP at the largest cutoff
  - semantic_similarity: `id`, `category`, `subcategory`, `difficulty`,
    `pos_sim`, `neg_sim`, `margin`, `correct`
  - linguistic_robustness: the same triplet fields plus `group` and `family`
    for relative triplets; `id`, `category`, `similarity`, `correct`, `group:
    "typo"` for typo pairs
  - vector_arithmetic: `id`, `category`, `subcategory`, `rank`, `top1`,
    `correct`

`EvaluationResult.load(path)` reads it back. Robustness metrics under
`legacy_threshold_summary` (and the `legacy_*` export columns) compare raw
cosine scores with fixed thresholds; cosine scales differ between models, so
they are not comparable across models.

## Test data

One JSON file with `metadata` and any of the four tasks under `tasks`:

```json
{
  "metadata": {"version": "1.0", "description": "...", "language": "tr"},
  "tasks": {
    "information_retrieval": {
      "name": "IR", "corpus": {"c0": "..."}, "queries": {"q0": "..."},
      "relevant_docs": {"q0": {"c0": 2}},
      "config": {"ndcg_at_k": [1, 3, 5, 10], "mrr_at_k": [10], "map_at_k": [10]}
    },
    "semantic_similarity": {
      "name": "STS", "triplets": [
        {"id": "t0", "anchor": "...", "positive": "...", "negative": "...",
         "category": "...", "difficulty": "kolay"}]
    },
    "linguistic_robustness": {
      "name": "Robustness",
      "morphology": [{"id": "m0", "original": "...", "modified": "...",
                      "contrast": "...", "category": "iyelik"}],
      "typo": [{"id": "y0", "correct": "...", "typo": "...", "type": "harf"}],
      "negation": [{"id": "n0", "sentence1": "...", "sentence2": "...",
                    "rewrite1": "...", "rewrite2": "...", "type": "zıt_kelime"}]
    },
    "vector_arithmetic": {
      "name": "Analogy", "analogies": [
        {"id": "a0", "a": "baba", "b": "erkek", "c": "kadın", "d": "anne",
         "category": "cinsiyet", "subcategory": "genel_turkce"}]
    }
  }
}
```

Relevance grades are 0 (not relevant), 1 (partly) and 2 (full answer). With
`contrast` (morphology) and `rewrite1`/`rewrite2` (negation), robustness is
measured as relative triplets: the anchor must be closer to its own variant
than to the contrast. `semeval init` writes a template; `semeval validate
file.json` checks one.

## Own encoders

```python
from semeval.core.base_encoder import BaseEncoder

class MyEncoder(BaseEncoder):
    model_name = "my-model"

    def encode(self, texts, convert_to_tensor=False, role=None, **kwargs):
        ...  # return an array or tensor of shape (len(texts), dim)

    def get_embedding_dim(self):
        return 768
```

`role` is `"query"`, `"document"` or `"sts"`; ignore it if the model needs no
instructions.

## Tests

```bash
uv run pytest            # full suite, a few minutes on CPU
```

Library tests use a small cached model on CPU or fake encoders; they do not
download weights.
