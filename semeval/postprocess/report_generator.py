"""Markdown report for an in-memory evaluation result.

Kept for code that used ``ReportGenerator``. It writes the same report as
``semeval report``. The former rating labels and recommendations were
removed: fixed cut-offs such as "NDCG@10 >= 0.8 is excellent" had no basis.
"""

from pathlib import Path
from typing import Optional

from .report import report_blocks, to_markdown


class ReportGenerator:
    """Write a Markdown report for an ``EvaluationResult``.

    Examples
    --------
    >>> ReportGenerator().generate_report(result, "reports/run.md")
    """

    def generate_report(
        self,
        result,
        output_path: str,
        model_name: Optional[str] = None,
        include_recommendations: bool = False,
    ) -> Path:
        """Write the report; ``include_recommendations`` is ignored."""
        label = model_name or result.metadata.get("model") or "result"
        text = to_markdown(report_blocks({label: result.to_dict()}))
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        return out
