"""Paired comparison for in-memory evaluation results.

Kept for code that used ``ModelComparator``. It now writes the paired
comparison of ``semeval compare`` (per-item counts, exact McNemar p, Wilson
intervals). The former "winner", point ranking and recommendations were
removed: they had no statistical basis.
"""

from pathlib import Path
from typing import Any, Dict

from .paired import compare_runs, comparison_blocks
from .report import to_markdown


class ModelComparator:
    """Compare ``EvaluationResult`` objects of the same test data.

    Examples
    --------
    >>> ModelComparator().compare_models({"A": result_a, "B": result_b}, "cmp.md")
    """

    def compare_models(
        self, results: Dict[str, Any], output_path: str, include_details: bool = True
    ) -> Dict[str, Any]:
        """Write the comparison as Markdown and return it as data.

        ``include_details`` is ignored.
        """
        runs = {}
        for name, result in results.items():
            data = result.to_dict()
            data["metadata"] = {**data["metadata"], "model": name}
            runs[name] = data
        comparison = compare_runs(runs)
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(to_markdown(comparison_blocks(comparison)), encoding="utf-8")
        return comparison
