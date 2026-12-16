"""Post-processing of saved evaluation results.

- :mod:`.paired`: item-by-item model comparison (McNemar, Wilson intervals)
- :mod:`.report`: Markdown and HTML reports
- :class:`ResultsExporter`: CSV / Markdown tables of headline metrics
"""

from .model_comparator import ModelComparator
from .paired import ComparisonError, compare_runs, load_run
from .report import write_report
from .report_generator import ReportGenerator
from .results_exporter import ResultsExporter

__all__ = [
    "ComparisonError",
    "compare_runs",
    "load_run",
    "write_report",
    "ResultsExporter",
    "ReportGenerator",
    "ModelComparator",
]
