"""Compare command - paired comparison of saved results."""

import json
from pathlib import Path
from typing import List, Optional

import typer

from ..utils.output import console, error, success, warning


def compare(
    results: List[Path] = typer.Argument(
        ..., help="Two or more result JSON files written by 'semeval eval'", exists=True
    ),
    data: Optional[Path] = typer.Option(
        None,
        "--data",
        "-d",
        help="Test data file. Needed for retrieval in older result files; "
        "checked against the data hash stored in the results.",
        exists=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Also write the comparison: .md (Markdown), .html or .json",
    ),
):
    """Compare saved results item by item (no model is loaded).

    For each task and each pair of models: items only A gets right, items
    only B gets right, the exact McNemar p value, and a 95% Wilson interval
    for each model's rate. Fails if the results come from different data or
    have different item ids.

    Examples:
        semeval compare results/a.json results/b.json
        semeval compare results/*.json -o comparison.md
    """
    import warnings

    from semeval.postprocess.paired import (
        ComparisonError,
        compare_runs,
        comparison_blocks,
        load_run,
    )
    from semeval.postprocess.report import to_html, to_markdown

    try:
        runs = {str(p): load_run(str(p)) for p in results}
        with warnings.catch_warnings():
            # Warnings are printed below and kept in the output.
            warnings.simplefilter("ignore")
            comparison = compare_runs(runs, str(data) if data else None)
    except ComparisonError as e:
        error(str(e))
        raise typer.Exit(code=1) from None

    for message in comparison["warnings"]:
        warning(message)
    blocks = comparison_blocks(comparison)
    markdown = to_markdown(blocks)
    console.print(markdown, markup=False, highlight=False)

    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        if output.suffix == ".json":
            text = json.dumps(comparison, ensure_ascii=False, indent=2)
        elif output.suffix in (".html", ".htm"):
            text = to_html(blocks, title="Paired comparison")
        else:
            text = markdown
        output.write_text(text, encoding="utf-8")
        success(f"Comparison written to {output}")
