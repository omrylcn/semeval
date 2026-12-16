"""Offline regression checks for v4.1 relative scores and candidate selection."""

import json
from pathlib import Path

import pytest
import torch
from pydantic import ValidationError

from semeval.core.schemas import LinguisticRobustnessData, VectorArithmeticData
from semeval.tasks.linguistic_robustness import LinguisticRobustness
from semeval.tasks.vector_arithmetic import VectorArithmetic

ROOT = Path(__file__).resolve().parents[1]


def dataset(v):
    return json.loads((ROOT / f"data/test_data_{v}.json").read_text())["tasks"]


class Toy:
    def encode(self, texts, **kwargs):
        assert kwargs["role"] == "sts"
        return torch.tensor(
            [
                [0.0, 1.0]
                if text in ("p", "a")
                else [1.0, 0.0]
                if text == "q"
                else [1.0, 1.0]
                for text in texts
            ]
        )


def test_no_old_contrasts():
    assert not LinguisticRobustnessData.model_validate(
        dataset("v4")["linguistic_robustness"]
    ).relative_triplets()


def test_complete_data():
    lr = LinguisticRobustnessData.model_validate(
        dataset("v4_1")["linguistic_robustness"]
    )
    rows = lr.relative_triplets()
    assert len(rows["morphology"]) == 40
    assert len(rows["negation"]) == 80
    for left, right in zip(rows["negation"][::2], rows["negation"][1::2]):
        assert left.positive == right.negative and left.negative == right.positive
        assert left.anchor != right.negative and right.anchor != left.negative


def test_malformed():
    with pytest.raises(ValidationError):
        LinguisticRobustnessData(
            name="bad",
            negation=[
                {
                    "id": "n",
                    "type": "test",
                    "sentence1": "a",
                    "sentence2": "b",
                    "rewrite1": "p",
                }
            ],
        )
    with pytest.raises(ValidationError):
        LinguisticRobustnessData(
            name="bad",
            morphology=[
                {
                    "id": "m",
                    "category": "test",
                    "original": "a",
                    "modified": "p",
                    "contrast": "p",
                }
            ],
        )


def test_tie_and_family():
    data = LinguisticRobustnessData(
        name="relative",
        negation=[
            {
                "id": "n",
                "type": "test",
                "sentence1": "a",
                "sentence2": "b",
                "rewrite1": "p",
                "rewrite2": "q",
            }
        ],
    )
    result = LinguisticRobustness(Toy(), data).run()
    assert result.status == "success", result.error_message
    stats = result.metrics["relative"]["negation"]
    assert stats["accuracy"] == 0.5 and stats["ties"] == 1
    assert stats["family_accuracy"] == 0.0
    assert [row["correct"] for row in result.item_scores] == [True, False]


def test_extra_candidates():
    data = VectorArithmeticData.model_validate(dataset("v4_1")["vector_arithmetic"])
    task = VectorArithmetic(Toy(), data)
    task._build_vocabulary()
    assert len(task.vocabulary) == 379 and "okuldan" in task.vocabulary
    data.config.vocabulary_expansion = False
    task._build_vocabulary()
    assert len(task.vocabulary) == 257 and "okuldan" not in task.vocabulary


def test_review_coverage():
    import csv
    import hashlib

    review = ROOT / "data/v4_1_review"

    def records(path):
        with path.open() as f:
            return list(csv.DictReader(f, delimiter="\t"))

    decisions = records(ROOT / "docs/v4/ikinci_okuma/kararlar.tsv")
    required = {r["kimlik"] for r in decisions if r["karar"] == "D"}
    changes = records(review / "degisiklikler.tsv")
    assert len(required) == 13
    assert required <= {r["kimlik"] for r in changes}
    key = json.loads((review / "anahtar.json").read_text())
    assert (
        key["sha256"]
        == hashlib.sha256((ROOT / "data/test_data_v4_1.json").read_bytes()).hexdigest()
    )
    answers = {r["id"]: r["answer"] for r in key["items"].values()}
    assert len(answers) == 543
    pairs = records(review / "kismi_etiketler.tsv")
    assert len(pairs) == 34
    for version in ("v3", "v4", "v4.1"):
        grades = dataset(version.replace(".", "_"))["information_retrieval"][
            "relevant_docs"
        ]
        assert {
            f"{q}/{c}" for q, docs in grades.items() for c, g in docs.items() if g == 1
        } == {r["çift"] for r in pairs if r[version] == "1"}
        for row in pairs:
            q, c = row["çift"].split("/")
            assert grades[q].get(c, 0) == int(row[version])
            assert answers[row["çift"]] == int(row["v4.1"])
