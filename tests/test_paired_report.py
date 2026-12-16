"""Paired comparison, reports and the compare/report CLI on saved results."""

import json
from pathlib import Path

import pytest
import typer
from typer.testing import CliRunner

from semeval.cli.commands.compare import compare as compare_cmd
from semeval.cli.commands.report import report as report_cmd
from semeval.core.runner import EvaluationResult
from semeval.postprocess import ModelComparator, ReportGenerator, ResultsExporter
from semeval.postprocess.paired import (
    ComparisonError,
    compare_runs,
    item_outcomes,
    mcnemar_exact,
    wilson_interval,
)
from semeval.postprocess.report import to_html, to_markdown, write_report


def make_run(model, sim_correct, va_ranks=(1, 2), sha="abc", ir=None):
    """A saved result as plain data, in the format of EvaluationResult.save."""
    sim_items = [
        {"id": f"s{i}", "correct": ok, "pos_sim": 0.5, "neg_sim": 0.4, "margin": 0.1}
        for i, ok in enumerate(sim_correct)
    ]
    tasks = [
        {
            "task_name": "semantic_similarity",
            "status": "success",
            "metrics": {"accuracy": sum(sim_correct) / len(sim_correct)},
            "runtime_seconds": 1.0,
            "item_scores": sim_items,
        },
        {
            "task_name": "vector_arithmetic",
            "status": "success",
            "metrics": {"top_k_accuracy": {}, "mean_rank": 1.5, "mrr": 0.75},
            "runtime_seconds": 1.0,
            # Older files: rank only, no "correct".
            "item_scores": [{"id": f"a{i}", "rank": r} for i, r in enumerate(va_ranks)],
        },
    ]
    if ir is not None:
        tasks.append(
            {
                "task_name": "information_retrieval",
                "status": "success",
                "metrics": {"cosine-NDCG@10": 1.0},
                "runtime_seconds": 1.0,
                "item_scores": ir,
            }
        )
    metadata = {"model": model, "data_source": "d.json", "version": "1"}
    if sha is not None:
        metadata["run"] = {
            "data_sha256": sha,
            "encoder": {
                "encoder": "X",
                "path": model,
                "dtype": "float32",
                "prompts": {"sts": "S: "},
            },
            "packages": {"torch": "2"},
            "batch_size": 8,
        }
    return {"metadata": metadata, "total_runtime": 2.0, "task_results": tasks}


def test_mcnemar_exact_matches_binomial_test():
    # Reference values from scipy.stats.binomtest(k, n, 0.5).pvalue
    assert mcnemar_exact(1, 6) == pytest.approx(0.125)
    assert mcnemar_exact(13, 3) == pytest.approx(0.021270751953125)
    assert mcnemar_exact(24, 1) == pytest.approx(1.5497207641601562e-06)
    assert mcnemar_exact(300, 260) == pytest.approx(0.0992558700573967)
    assert mcnemar_exact(5, 5) == 1.0 and mcnemar_exact(0, 0) == 1.0


def test_wilson_interval():
    lo, hi = wilson_interval(38, 48)
    assert lo == pytest.approx(0.65741, abs=1e-5) and hi == pytest.approx(
        0.88270, abs=1e-5
    )
    assert wilson_interval(0, 10)[0] == 0.0 and wilson_interval(10, 10)[1] == 1.0
    assert wilson_interval(0, 0) == (0.0, 1.0)


def test_compare_counts_discordant_items():
    a = make_run("A", [True, True, False, False, True])
    b = make_run("B", [True, False, True, False, False], va_ranks=(1, 1))
    result = compare_runs({"a.json": a, "b.json": b})
    assert result["models"] == ["A", "B"] and not result["warnings"]
    sim, va = result["sections"]
    assert sim["section"] == "semantic_similarity" and sim["n"] == 5
    pair = sim["pairs"][0]
    assert (pair["only_a"], pair["only_b"], pair["both"], pair["neither"]) == (
        2,
        1,
        1,
        1,
    )
    assert pair["mcnemar_p"] == pytest.approx(1.0)
    assert sim["models"]["A"]["correct"] == 3 and sim["models"]["B"]["rate"] == 0.4
    # vector arithmetic falls back to rank == 1 for older files
    assert va["models"]["A"]["correct"] == 1 and va["models"]["B"]["correct"] == 2


def test_compare_three_models_gives_every_pair():
    runs = {k: make_run(k, [True, False]) for k in ("A", "B", "C")}
    pairs = compare_runs(runs)["sections"][0]["pairs"]
    assert [(p["a"], p["b"]) for p in pairs] == [("A", "B"), ("A", "C"), ("B", "C")]


def test_compare_fails_on_different_data_hash():
    with pytest.raises(ComparisonError, match="different test data"):
        compare_runs(
            {"a": make_run("A", [True]), "b": make_run("B", [True], sha="xyz")}
        )


def test_compare_fails_on_different_item_ids():
    b = make_run("B", [True, True])
    b["task_results"][0]["item_scores"][1]["id"] = "other"
    with pytest.raises(ComparisonError, match="item ids differ"):
        compare_runs({"a": make_run("A", [True, True]), "b": b})


def test_compare_fails_on_duplicate_ids():
    b = make_run("B", [True, True])
    b["task_results"][0]["item_scores"][1]["id"] = "s0"
    with pytest.raises(ComparisonError, match="duplicate"):
        compare_runs({"a": make_run("A", [True, True]), "b": b})


def test_compare_old_files_warn_visibly():
    a, b = make_run("A", [True], sha=None), make_run("B", [False], sha=None)
    with pytest.warns(UserWarning, match="No run record or data hash in A, B"):
        result = compare_runs({"a": a, "b": b})
    assert "No run record" in result["warnings"][0]
    assert "Warning: No run record" in to_markdown(
        __import__("semeval.postprocess.paired", fromlist=["x"]).comparison_blocks(
            result
        )
    )


def test_compare_skips_failed_or_missing_task_with_warning():
    a, b = make_run("A", [True]), make_run("B", [True])
    b["task_results"][0]["status"] = "failed"
    del b["task_results"][1]
    with pytest.warns(UserWarning):
        result = compare_runs({"a": a, "b": b})
    assert result["sections"] == []
    assert any("semantic_similarity skipped" in w for w in result["warnings"])
    assert any("vector_arithmetic skipped" in w for w in result["warnings"])


def test_same_model_twice_uses_file_names():
    result = compare_runs(
        {"x.json": make_run("M", [True]), "y.json": make_run("M", [False])}
    )
    assert result["models"] == ["x", "y"]


def test_retrieval_new_files_use_stored_correct():
    ir_a = [{"id": "q1", "top_ids": ["d1"], "correct": True, "first_full_rank": 1}]
    ir_b = [{"id": "q1", "top_ids": ["d2"], "correct": False, "first_full_rank": 3}]
    result = compare_runs(
        {"a": make_run("A", [True], ir=ir_a), "b": make_run("B", [True], ir=ir_b)}
    )
    ir = [s for s in result["sections"] if s["section"] == "information_retrieval"][0]
    assert ir["pairs"][0]["only_a"] == 1


def test_retrieval_old_files_need_grades(tmp_path):
    data = tmp_path / "data.json"
    data.write_text(
        json.dumps(
            {
                "tasks": {
                    "information_retrieval": {
                        "relevant_docs": {"q1": {"d1": 2, "d2": 1}}
                    }
                }
            }
        )
    )
    ir_a = [{"id": "q1", "top_ids": ["d1", "d2"]}]
    ir_b = [{"id": "q1", "top_ids": ["d2", "d1"]}]  # grade 1 first: not correct
    runs = {
        "a": make_run("A", [True], sha=None, ir=ir_a),
        "b": make_run("B", [True], sha=None, ir=ir_b),
    }
    with pytest.warns(UserWarning):
        skipped = compare_runs(runs)
    assert any("information_retrieval skipped" in w for w in skipped["warnings"])
    with pytest.warns(UserWarning):
        result = compare_runs(runs, str(data))
    ir = [s for s in result["sections"] if s["section"] == "information_retrieval"][0]
    assert ir["models"]["A"]["correct"] == 1 and ir["models"]["B"]["correct"] == 0


def test_data_file_must_match_stored_hash(tmp_path):
    data = tmp_path / "data.json"
    data.write_text("{}")
    with pytest.raises(ComparisonError, match="is not the data"):
        compare_runs(
            {"a": make_run("A", [True]), "b": make_run("B", [True])}, str(data)
        )


def test_robustness_sections_by_group_and_legacy_typo():
    task = {
        "task_name": "linguistic_robustness",
        "item_scores": [
            {"id": "m0", "correct": True, "group": "morphology"},
            {"id": "n0/A", "correct": False, "group": "negation"},
            {"id": "t0", "correct": True, "group": "typo"},
        ],
    }
    assert item_outcomes(task) == {
        "linguistic_robustness/morphology": {"m0": True},
        "linguistic_robustness/negation": {"n0/A": False},
        "linguistic_robustness/typo": {"t0": True},
    }
    a = make_run("A", [True])
    a["task_results"].append(
        {**task, "status": "success", "metrics": {}, "runtime_seconds": 1}
    )
    b = make_run("B", [True])
    b["task_results"].append(
        {**task, "status": "success", "metrics": {}, "runtime_seconds": 1}
    )
    sections = {s["section"]: s for s in compare_runs({"a": a, "b": b})["sections"]}
    assert sections["linguistic_robustness/typo"]["legacy_threshold"]
    assert not sections["linguistic_robustness/morphology"]["legacy_threshold"]


def test_markdown_and_html_rendering_escape():
    blocks = [
        ("h", 1, "T <x>"),
        ("p", "a & b"),
        ("list", ["one"]),
        ("table", ["k", "v"], [["a|b", 0.5], ["n", None]]),
    ]
    md = to_markdown(blocks)
    assert "# T <x>" in md and "| a\\|b | 0.5000 |" in md and "| n | - |" in md
    page = to_html(blocks)
    assert page.startswith("<!DOCTYPE html>") and "T &lt;x&gt;" in page
    assert "a &amp; b" in page and "<script" not in page and "http" not in page


def save(tmp_path, name, run):
    path = tmp_path / f"{name}.json"
    path.write_text(json.dumps(run))
    return str(path)


def test_write_report_single_and_multi(tmp_path):
    a = save(tmp_path, "a", make_run("A", [True, False]))
    b = save(tmp_path, "b", make_run("B", [True, True]))
    single = write_report([a])
    assert single.name == "a.md"
    text = single.read_text()
    assert "## A" in text and "dtype float32" in text and "Prompt sts: 'S: '" in text
    assert (
        "semantic_similarity: 1/2 correct" in text and "Paired comparison" not in text
    )
    assert "Excellent" not in text and "Recommend" not in text
    page = write_report([a, b], str(tmp_path / "r.html"), format="html").read_text()
    assert "<h2>Paired comparison</h2>" in page and "McNemar" in page


def test_report_shows_why_comparison_is_impossible(tmp_path):
    a = save(tmp_path, "a", make_run("A", [True]))
    b = save(tmp_path, "b", make_run("B", [True], sha="other"))
    text = write_report([a, b], str(tmp_path / "r.md")).read_text()
    assert "Not possible: Results come from different test data" in text


def test_report_marks_old_files(tmp_path):
    a = save(tmp_path, "a", make_run("A", [True], sha=None))
    assert "No run record" in write_report([a]).read_text()


def test_write_report_rejects_unknown_format(tmp_path):
    a = save(tmp_path, "a", make_run("A", [True]))
    with pytest.raises(ValueError, match="Unknown format"):
        write_report([a], format="pdf")


def test_evaluation_result_load_and_legacy_wrappers(tmp_path):
    path = save(tmp_path, "a", make_run("A", [True, False]))
    result = EvaluationResult.load(path)
    assert result.task_results[0].item_scores[0]["id"] == "s0"
    assert result.to_dict()["metadata"]["run"]["batch_size"] == 8

    md = ReportGenerator().generate_report(result, str(tmp_path / "g.md"))
    assert "semantic_similarity: 1/2 correct" in md.read_text()

    other = EvaluationResult.load(save(tmp_path, "b", make_run("B", [True, True])))
    cmp = ModelComparator().compare_models(
        {"A": result, "B": other}, str(tmp_path / "c.md")
    )
    assert cmp["sections"][0]["pairs"][0]["only_b"] == 1
    assert "Winner" not in (tmp_path / "c.md").read_text()

    exporter = ResultsExporter()
    df = exporter.export_csv(result, str(tmp_path / "m.csv"))
    assert list(df["task"]) == ["semantic_similarity", "vector_arithmetic"]
    exporter.export_markdown(result, str(tmp_path / "m.md"))
    assert "Triplet Accuracy" in (tmp_path / "m.md").read_text()
    paths = exporter.export_per_task(result, str(tmp_path / "per_task"))
    assert set(paths) == {"semantic_similarity", "vector_arithmetic"}
    assert all(Path(p).exists() for d in paths.values() for p in d.values())
    exported = exporter.export_all(result, str(tmp_path / "all"))
    assert EvaluationResult.load(exported["json"]).task_results[0].item_scores
    exporter.export_json(result, str(tmp_path / "full.json"))
    assert EvaluationResult.load(str(tmp_path / "full.json")).metadata["model"] == "A"


def test_load_rejects_other_json(tmp_path):
    path = tmp_path / "x.json"
    path.write_text("{}")
    with pytest.raises(ValueError):
        EvaluationResult.load(str(path))


@pytest.fixture
def app():
    app = typer.Typer()
    app.command("compare")(compare_cmd)
    app.command("report")(report_cmd)
    return app


def test_cli_compare(app, tmp_path):
    a = save(tmp_path, "a", make_run("A", [True, True, False]))
    b = save(tmp_path, "b", make_run("B", [False, True, False]))
    out = tmp_path / "cmp.json"
    result = CliRunner().invoke(app, ["compare", a, b, "-o", str(out)])
    assert result.exit_code == 0, result.stdout
    assert "Only A correct" in result.stdout and "McNemar" in result.stdout
    saved = json.loads(out.read_text())
    assert saved["sections"][0]["pairs"][0]["only_a"] == 1


def test_cli_compare_fails_clearly(app, tmp_path):
    a = save(tmp_path, "a", make_run("A", [True]))
    b = save(tmp_path, "b", make_run("B", [True], sha="other"))
    result = CliRunner().invoke(app, ["compare", a, b])
    assert result.exit_code == 1
    assert "different test data" in result.stdout


def test_cli_compare_warns_for_old_files(app, tmp_path):
    a = save(tmp_path, "a", make_run("A", [True], sha=None))
    b = save(tmp_path, "b", make_run("B", [True], sha=None))
    result = CliRunner().invoke(app, ["compare", a, b])
    assert result.exit_code == 0 and "No run record" in result.stdout


def test_cli_report(app, tmp_path):
    a = save(tmp_path, "a", make_run("A", [True]))
    b = save(tmp_path, "b", make_run("B", [True]))
    out = tmp_path / "r.html"
    result = CliRunner().invoke(app, ["report", a, b, "-f", "html", "-o", str(out)])
    assert result.exit_code == 0, result.stdout
    assert "<h2>Paired comparison</h2>" in out.read_text()
    bad = CliRunner().invoke(app, ["report", a, "-f", "pdf"])
    assert bad.exit_code == 1 and "Unknown format" in bad.stdout
