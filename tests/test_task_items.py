"""Per-item records of the tasks, with a deterministic fake encoder."""

import torch

from semeval.core.base_encoder import BaseEncoder
from semeval.core.schemas import (
    InformationRetrievalData,
    LinguisticRobustnessData,
    VectorArithmeticData,
)
from semeval.metrics.similarity_metrics import cosine
from semeval.tasks import InformationRetrieval, LinguisticRobustness, VectorArithmetic


def char_vector(text):
    out = torch.zeros(64)
    for ch in text:
        out[ord(ch) % 64] += 1
    return out


class CountingEncoder(BaseEncoder):
    """Character-count vectors; records every text it is asked to encode."""

    model_name = "count"

    def __init__(self, dtype=torch.float32):
        self.calls = []
        self.dtype = dtype

    def encode(self, texts, convert_to_tensor=False, **kwargs):
        self.calls.append(list(texts))
        out = torch.stack([char_vector(t) for t in texts]).to(self.dtype)
        return out if convert_to_tensor else out.numpy()

    def get_embedding_dim(self):
        return 64


def test_retrieval_stores_rank_of_first_full_answer():
    data = InformationRetrievalData(
        name="r",
        corpus={"d1": "aaab", "d2": "aabb", "d3": "zzz"},
        queries={"q1": "aaa", "q2": "bbb"},
        relevant_docs={"q1": {"d1": 1, "d2": 2}, "q2": {"d1": 1}},
    )
    result = InformationRetrieval(CountingEncoder(), data).run()
    assert result.status == "success", result.error_message
    q1, q2 = result.item_scores
    assert q1["top_ids"] == ["d1", "d2", "d3"] and q1["top_grades"] == [1, 2, 0]
    assert q1["first_full_rank"] == 2 and q1["correct"] is False
    assert q2["first_full_rank"] is None and q2["correct"] is False
    assert abs(q1["top_scores"][0] - 3 / 10**0.5) < 1e-6
    assert q1["mrr@10"] == 1.0  # MRR counts any relevant document


def test_retrieval_correct_when_full_answer_first():
    data = InformationRetrievalData(
        name="r",
        corpus={"d1": "aaa", "d2": "bbb"},
        queries={"q1": "aaa"},
        relevant_docs={"q1": {"d1": 2}},
    )
    (row,) = InformationRetrieval(CountingEncoder(), data).run().item_scores
    assert row["first_full_rank"] == 1 and row["correct"] is True


def robustness_data():
    return LinguisticRobustnessData(
        name="lr",
        morphology=[
            {
                "id": "m0",
                "original": "ev",
                "modified": "evim",
                "contrast": "evler",
                "category": "iyelik",
            },
        ],
        typo=[{"id": "t0", "correct": "kalem", "typo": "kalme", "type": "harf"}],
        negation=[
            {
                "id": "n0",
                "sentence1": "geldi",
                "sentence2": "gelmedi",
                "rewrite1": "o geldi",
                "rewrite2": "o gelmedi",
                "type": "olumsuz",
            },
        ],
    )


def test_robustness_encodes_each_text_once():
    encoder = CountingEncoder()
    result = LinguisticRobustness(encoder, robustness_data()).run()
    assert result.status == "success", result.error_message
    encoded = [t for call in encoder.calls for t in call]
    assert len(encoder.calls) == 1
    assert sorted(encoded) == sorted(
        {
            "ev",
            "evim",
            "evler",
            "kalem",
            "kalme",
            "geldi",
            "gelmedi",
            "o geldi",
            "o gelmedi",
        }
    )
    rows = {(r["group"], r["id"]): r for r in result.item_scores}
    m0 = rows[("morphology", "m0")]
    expected = cosine(char_vector("ev"), char_vector("evim")).item()
    assert abs(m0["pos_sim"] - expected) < 1e-6
    assert set(rows) == {
        ("typo", "t0"),
        ("morphology", "m0"),
        ("negation", "n0/A"),
        ("negation", "n0/B"),
    }
    # The task keeps the caller's encoder after the run.
    assert LinguisticRobustness(encoder, robustness_data()).encoder is encoder


def test_robustness_marks_threshold_rates_as_legacy():
    result = LinguisticRobustness(CountingEncoder(), robustness_data()).run()
    assert "legacy_threshold_summary" in result.metrics
    columns = LinguisticRobustness.get_export_columns(result)
    assert "legacy_typo_success" in columns and "typo_success" not in columns
    text = "\n".join(LinguisticRobustness.format_markdown_report(result))
    assert "legacy" in text


def test_robustness_without_contrasts_still_marks_legacy():
    data = LinguisticRobustnessData(
        name="lr",
        typo=[{"id": "t0", "correct": "kalem", "typo": "kalme", "type": "harf"}],
    )
    result = LinguisticRobustness(CountingEncoder(), data).run()
    assert result.status == "success" and "legacy_threshold_summary" in result.metrics


def test_analogy_items_have_correct_flag_and_float32_vectors():
    data = VectorArithmeticData(
        name="va",
        analogies=[
            {
                "id": "a0",
                "a": "ab",
                "b": "a",
                "c": "c",
                "d": "bc",
                "category": "x",
                "subcategory": "genel_turkce",
            }
        ],
    )
    task = VectorArithmetic(CountingEncoder(dtype=torch.float16), data)
    result = task.run()
    assert result.status == "success", result.error_message
    (row,) = result.item_scores
    assert row["rank"] == 1 and row["correct"] is True
    assert task.vocabulary_embeddings.dtype == torch.float32


def test_reports_have_no_rating_labels():
    from semeval.tasks import InformationRetrieval as IR
    from semeval.tasks import SemanticSimilarity as SS
    from semeval.tasks.base import TaskResult

    ir = TaskResult(
        task_name="information_retrieval",
        status="success",
        metrics={"cosine-NDCG@1": 1.0, "cosine-NDCG@10": 0.95, "cosine-MAP@10": 0.9},
        runtime_seconds=1,
    )
    ss = TaskResult(
        task_name="semantic_similarity",
        status="success",
        metrics={"accuracy": 0.95, "avg_margin": 0.4},
        runtime_seconds=1,
    )
    text = "\n".join(IR.format_markdown_report(ir) + SS.format_markdown_report(ss))
    for word in ("Excellent", "Good", "Poor", "Moderate", "Strong", "Weak"):
        assert word not in text
    # MAP was computed only at 10; other cutoffs are shown as missing, not 0.
    map_row = [line for line in text.splitlines() if line.startswith("| MAP")][0]
    assert map_row.split("|")[2].strip() == "-" and "0.9000" in map_row
    assert IR.get_export_columns(ir)["mrr@10"] is None
