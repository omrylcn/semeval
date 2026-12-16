"""Markdown and HTML reports from saved evaluation results.

A report is built as a list of blocks and rendered to either format:

- ``("h", level, text)`` heading
- ``("p", text)`` paragraph
- ``("list", [text, ...])`` bullet list
- ``("table", [header, ...], [[cell, ...], ...])`` table

Reports state what was measured and how; they do not grade results.
"""

import html
from pathlib import Path
from typing import Any, Dict, List, Optional

from .paired import (
    LEGACY_SECTIONS,
    ComparisonError,
    compare_runs,
    comparison_blocks,
    item_outcomes,
    load_run,
    relevance_grades,
    run_labels,
    wilson_interval,
)

FORMATS = {"markdown": ".md", "html": ".html"}
CORRECT_MEANS = {
    "information_retrieval": "a grade-2 document ranked first",
    "vector_arithmetic": "expected word ranked first",
    "linguistic_robustness/typo": "cosine at or above the typo threshold",
}


def _cell(value: Any) -> str:
    if value is None:
        return "-"
    if isinstance(value, float):
        return f"{value:.4f}"
    return str(value)


def to_markdown(blocks: List[tuple]) -> str:
    """Render blocks as Markdown."""
    lines: List[str] = []
    for block in blocks:
        kind = block[0]
        if kind == "h":
            lines += ["#" * block[1] + " " + block[2], ""]
        elif kind == "p":
            lines += [block[1], ""]
        elif kind == "list":
            lines += [f"- {item}" for item in block[1]] + [""]
        elif kind == "table":
            header, rows = block[1], block[2]
            esc = lambda v: _cell(v).replace("|", "\\|")  # noqa: E731
            lines.append("| " + " | ".join(esc(h) for h in header) + " |")
            lines.append("|" + "---|" * len(header))
            lines += ["| " + " | ".join(esc(c) for c in row) + " |" for row in rows]
            lines.append("")
    return "\n".join(lines)


_STYLE = (
    "body{font-family:sans-serif;max-width:60em;margin:2em auto;padding:0 1em}"
    "table{border-collapse:collapse;margin:0 0 1em}"
    "th,td{border:1px solid #bbb;padding:.25em .6em;text-align:left}"
    "th{background:#eee}"
)


def to_html(blocks: List[tuple], title: str = "Evaluation report") -> str:
    """Render blocks as a self-contained HTML page (no scripts, no links)."""
    e = html.escape
    parts = [
        "<!DOCTYPE html>",
        '<html><head><meta charset="utf-8">',
        f"<title>{e(title)}</title><style>{_STYLE}</style></head><body>",
    ]
    for block in blocks:
        kind = block[0]
        if kind == "h":
            parts.append(f"<h{block[1]}>{e(block[2])}</h{block[1]}>")
        elif kind == "p":
            parts.append(f"<p>{e(block[1])}</p>")
        elif kind == "list":
            parts.append(
                "<ul>" + "".join(f"<li>{e(str(i))}</li>" for i in block[1]) + "</ul>"
            )
        elif kind == "table":
            head = "".join(f"<th>{e(_cell(h))}</th>" for h in block[1])
            body = "".join(
                "<tr>" + "".join(f"<td>{e(_cell(c))}</td>" for c in row) + "</tr>"
                for row in block[2]
            )
            parts.append(f"<table><tr>{head}</tr>{body}</table>")
    parts.append("</body></html>")
    return "\n".join(parts)


def _provenance(run: Dict[str, Any]) -> List[str]:
    meta = run.get("metadata", {})
    record = meta.get("run")
    items = [
        f"Test data: {meta.get('data_source', '-')} (version {meta.get('version', '-')})",
        f"Total runtime: {run.get('total_runtime', 0):.1f}s",
    ]
    if not record:
        return items + [
            "No run record: this file was written before run records were added, "
            "so model revision, dtype, prompts and package versions are unknown."
        ]
    enc = record.get("encoder", {})
    items += [
        f"Data sha256: {record.get('data_sha256', '-')}",
        f"Encoder: {enc.get('encoder', '-')}, path {enc.get('path', '-')}, "
        f"revision {enc.get('revision') or '-'}",
        f"dtype {enc.get('dtype', '-')}, device {enc.get('device', '-')}, "
        f"max_seq_length {enc.get('max_seq_length', '-')}, "
        f"batch_size {record.get('batch_size', '-')}",
    ]
    for role, prompt in (enc.get("prompts") or {}).items():
        items.append(f"Prompt {role}: {prompt!r}")
    packages = ", ".join(f"{k} {v}" for k, v in (record.get("packages") or {}).items())
    items.append(f"Python {record.get('python', '-')}; {packages}")
    return items


def _task_blocks(task: Dict[str, Any], grades) -> List[tuple]:
    from ..tasks import TaskResult, get_task_class

    blocks: List[tuple] = [("h", 3, task["task_name"])]
    if task["status"] != "success":
        return blocks + [("p", f"Status {task['status']}: {task.get('error_message')}")]
    task_class = get_task_class(task["task_name"])
    if task_class is not None:
        columns = task_class.get_export_columns(TaskResult(**task))
        blocks.append(
            ("table", ["Metric", "Value"], [[k, v] for k, v in columns.items()])
        )
    outcomes = item_outcomes(task, grades)
    if outcomes is None:
        return blocks + [
            (
                "p",
                "Per-query correctness is not stored in this older file; "
                "pass the test data file to compute it.",
            )
        ]
    for section, ids in outcomes.items():
        n, k = len(ids), sum(ids.values())
        lo, hi = wilson_interval(k, n)
        legacy = " (legacy fixed threshold)" if section in LEGACY_SECTIONS else ""
        meaning = CORRECT_MEANS.get(section, "positive scored above negative")
        blocks.append(
            (
                "p",
                f"{section}{legacy}: {k}/{n} correct ({meaning}), rate "
                f"{k / n:.3f}, 95% Wilson interval {lo:.3f} to {hi:.3f}",
            )
        )
    return blocks


def report_blocks(
    runs: Dict[str, Dict[str, Any]], data_path: Optional[str] = None
) -> List[tuple]:
    """Blocks for one or more saved results; two or more add a paired comparison."""
    grades = relevance_grades(data_path) if data_path else None
    labels = run_labels(runs)
    blocks: List[tuple] = [("h", 1, "Evaluation report")]
    for key, run in runs.items():
        blocks += [
            ("h", 2, labels[key]),
            ("p", f"File: {key}"),
            ("list", _provenance(run)),
        ]
        for task in run["task_results"]:
            blocks += _task_blocks(task, grades)
    if len(runs) > 1:
        try:
            blocks += comparison_blocks(compare_runs(runs, data_path))
        except ComparisonError as exc:
            blocks += [("h", 2, "Paired comparison"), ("p", f"Not possible: {exc}")]
    return blocks


def write_report(
    paths: List[str],
    output: Optional[str] = None,
    format: str = "markdown",
    data_path: Optional[str] = None,
) -> Path:
    """Write a Markdown or HTML report for saved result files.

    Parameters
    ----------
    paths : list of str
        Result files written by ``EvaluationResult.save``.
    output : str, optional
        Output file. Default: the single input with a new suffix, or
        ``report.md`` / ``report.html`` for several inputs.
    format : str
        ``"markdown"`` or ``"html"``.
    data_path : str, optional
        Test data file, needed only for retrieval correctness in older files.
    """
    if format not in FORMATS:
        raise ValueError(f"Unknown format '{format}'. Use: {', '.join(FORMATS)}")
    runs = {str(p): load_run(str(p)) for p in paths}
    blocks = report_blocks(runs, data_path)
    text = to_html(blocks) if format == "html" else to_markdown(blocks)
    if output is None:
        output = (
            Path(paths[0]).with_suffix(FORMATS[format])
            if len(paths) == 1
            else Path("report" + FORMATS[format])
        )
    out = Path(output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return out
