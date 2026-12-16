"""Float32 scoring, reproducible run records and missing profiles."""

import json

import numpy as np
import torch

from semeval.core import model_profiles
from semeval.core.base_encoder import BaseEncoder
from semeval.core.runner import run_record
from semeval.core.schemas import InformationRetrievalData, LinguisticRobustnessData
from semeval.metrics.similarity_metrics import cosine
from semeval.tasks import InformationRetrieval, LinguisticRobustness


class HalfEncoder(BaseEncoder):
    """Deterministic float16 vectors from character counts."""

    model_name = "half"

    def encode(self, texts, convert_to_tensor=False, **kwargs):
        out = torch.zeros(len(texts), 64, dtype=torch.float16)
        for i, text in enumerate(texts):
            for ch in text:
                out[i, ord(ch) % 64] += 1
        return out if convert_to_tensor else out.numpy()

    def get_embedding_dim(self):
        return 64


def test_cosine_keeps_close_scores_apart():
    torch.manual_seed(0)
    a = torch.randn(2048)
    near, far = a + 0.05 * torch.randn(2048), a + 0.052 * torch.randn(2048)
    score = cosine(a.half(), torch.stack([near, far]).half())[0]
    assert score.dtype == torch.float32
    assert score[0] != score[1]
    exact = torch.nn.functional.cosine_similarity(a, near, dim=0)
    assert abs(score[0] - exact) < 1e-4


def test_cosine_accepts_numpy_rows():
    assert cosine(np.array([1.0, 0]), np.array([[2.0, 0], [0, 3]])).tolist() == [[1, 0]]


def test_typo_scores_are_kept_per_item():
    data = LinguisticRobustnessData(
        name="t",
        morphology=[],
        negation=[],
        typo=[{"id": "t1", "correct": "kalem", "typo": "kalme", "type": "harf"}],
    )
    result = LinguisticRobustness(HalfEncoder(), data).run()
    assert result.status == "success", result.error_message
    (row,) = [r for r in result.item_scores if r["group"] == "typo"]
    assert row["id"] == "t1" and row["correct"] and abs(row["similarity"] - 1) < 1e-5


def test_retrieval_keeps_scores():
    data = InformationRetrievalData(
        name="r",
        corpus={"c1": "elma", "c2": "zzz"},
        queries={"q1": "elma"},
        relevant_docs={"q1": {"c1": 2}},
    )
    result = InformationRetrieval(HalfEncoder(), data).run()
    assert result.status == "success", result.error_message
    row = result.item_scores[0]
    assert row["top_ids"][0] == "c1" and abs(row["top_scores"][0] - 1) < 1e-5


def test_run_record_has_data_hash_and_packages(tmp_path):
    path = tmp_path / "d.json"
    path.write_text("{}")
    record = run_record(HalfEncoder(), str(path), batch_size=8)
    assert len(record["data_sha256"]) == 64 and record["batch_size"] == 8
    assert record["packages"]["torch"] and record["encoder"]["model"] == "half"
    json.dumps(record)


def test_missing_default_profiles_are_empty(monkeypatch, tmp_path):
    monkeypatch.setattr(model_profiles, "DEFAULT_PROFILES_PATH", tmp_path / "yok.yaml")
    assert model_profiles.load_profiles() == {}




def test_saved_paths_hold_no_home_folder():
    from semeval.core.encoders.sentence_transformer_encoder import _portable
    from semeval.core.model_profiles import PROJECT_ROOT

    assert _portable(str(PROJECT_ROOT / "models" / "m")) == "models/m"
    assert _portable("/somewhere/else/m") == "m"
    assert _portable("BAAI/bge-m3") == "BAAI/bge-m3"
