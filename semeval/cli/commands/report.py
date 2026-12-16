"""Report command - Markdown or HTML report from saved results."""

from pathlib import Path
from typing import List, Optional

import typer

from ..utils.output import error, success


def report(
    results: List[Path] = typer.Argument(
        ..., help="Result JSON file(s) written by 'semeval eval'", exists=True
    ),
    format: str = typer.Option(
        "markdown", "--format", "-f", help="Output format: markdown or html"
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output file (default: input with .md/.html suffix, or report.md "
        "for several inputs)",
    ),
    data: Optional[Path] = typer.Option(
        None,
        "--data",
        "-d",
        help="Test data file, needed only for retrieval correctness in older results",
        exists=True,
    ),
):
    """Write a report from saved results (no model is loaded).

    Per run: how it was produced (model path, revision, dtype, prompts,
    package versions, data hash), headline metrics, and per-item rates with
    95% Wilson intervals. With two or more results, the paired comparison of
    'semeval compare' is added. The HTML file is self-contained.

    Examples:
        semeval report results/bilge-1b.json
        semeval report results/*.json --format html -o report.html
    """
    import warnings

    from semeval.postprocess.paired import ComparisonError
    from semeval.postprocess.report import FORMATS, write_report

    if format not in FORMATS:
        error(f"Unknown format '{format}'. Use: {', '.join(FORMATS)}")
        raise typer.Exit(code=1)
    try:
        with warnings.catch_warnings():
            # Comparison warnings are written into the report itself.
            warnings.simplefilter("ignore")
            out = write_report(
                [str(p) for p in results],
                str(output) if output else None,
                format=format,
                data_path=str(data) if data else None,
            )
    except (ComparisonError, ValueError, KeyError) as e:
        error(f"{type(e).__name__}: {e}")
        raise typer.Exit(code=1) from None
    success(f"Report written to {out}")
