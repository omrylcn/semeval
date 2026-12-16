"""Task runner for orchestrating evaluation tasks.

This module provides the main runner class that executes multiple
evaluation tasks and aggregates their results.
"""

import hashlib
import json
import platform
import time
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any, Dict, List, Optional

from ..tasks.base import TaskResult
from .base_encoder import BaseEncoder
from .base_loader import BaseDataLoader
from .config import SemEvalSettings, load_settings
from .exceptions import TaskConfigError, TaskExecutionError
from .loaders import JSONDataLoader
from .logging import get_logger, log_execution_time

logger = get_logger("semeval")


def _task_registry():
    """Task classes by name (imported late: tasks import core modules)."""
    from ..tasks.registry import TASK_REGISTRY

    return TASK_REGISTRY


def run_record(
    encoder: BaseEncoder, data_source: Optional[str] = None, **extra: Any
) -> Dict[str, Any]:
    """Everything needed to tell how a result was produced."""
    packages = {}
    for name in ("semeval", "torch", "transformers", "sentence-transformers", "numpy"):
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            packages[name] = None
    describe = getattr(encoder, "describe", None)
    record = {
        "encoder": describe() if callable(describe) else {"model": encoder.model_name},
        "python": platform.python_version(),
        "packages": packages,
        **extra,
    }
    if data_source is not None and Path(data_source).is_file():
        record["data_sha256"] = hashlib.sha256(
            Path(data_source).read_bytes()
        ).hexdigest()
    return record


class EvaluationResult:
    """Container for all evaluation results.

    Parameters
    ----------
    metadata : dict
        Test metadata
    task_results : list of TaskResult
        Results from individual tasks
    total_runtime : float
        Total runtime in seconds

    Attributes
    ----------
    metadata : dict
        Test metadata
    task_results : list of TaskResult
        Results from individual tasks
    total_runtime : float
        Total runtime in seconds
    """

    def __init__(
        self,
        metadata: Dict[str, Any],
        task_results: List[TaskResult],
        total_runtime: float,
    ):
        """Initialize evaluation result."""
        self.metadata = metadata
        self.task_results = task_results
        self.total_runtime = total_runtime

    def get_task_result(self, task_name: str) -> Optional[TaskResult]:
        """Get result for a specific task.

        Parameters
        ----------
        task_name : str
            Name of the task

        Returns
        -------
        TaskResult or None
            Task result if found
        """
        for result in self.task_results:
            if result.task_name == task_name:
                return result
        return None

    def get_summary(self) -> Dict[str, Any]:
        """Get summary of all results.

        Returns
        -------
        dict
            Summary dictionary with metadata, task statuses, and key metrics
        """
        summary = {
            "metadata": self.metadata,
            "total_runtime": self.total_runtime,
            "tasks": {},
        }

        for result in self.task_results:
            summary["tasks"][result.task_name] = {
                "status": result.status,
                "runtime": result.runtime_seconds,
                "metrics": result.metrics,
                "error": result.error_message if result.status == "failed" else None,
            }

        return summary

    def to_dict(self) -> Dict[str, Any]:
        """Full result, including per-item scores, as plain data."""
        return {
            "metadata": self.metadata,
            "total_runtime": self.total_runtime,
            "task_results": [r.model_dump() for r in self.task_results],
        }

    def save(self, path: str, format: str = "json") -> Path:
        """Write the full result to disk.

        Parameters
        ----------
        path : str
            Output file path. Parent directories are created.
        format : str
            Only ``"json"`` is supported.

        Returns
        -------
        Path
            The written file.
        """
        if format != "json":
            raise ValueError(
                f"Unsupported format '{format}'. Only 'json' is supported."
            )
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2, default=str)
        logger.info(f"Saved evaluation result to {out}")
        return out

    @classmethod
    def load(cls, path: str) -> "EvaluationResult":
        """Read a result written by :meth:`save`."""
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or "task_results" not in data:
            raise ValueError(f"{path} is not a saved evaluation result")
        return cls(
            metadata=data.get("metadata", {}),
            task_results=[TaskResult(**t) for t in data["task_results"]],
            total_runtime=data.get("total_runtime", 0.0),
        )

    def __repr__(self) -> str:
        """String representation."""
        return f"EvaluationResult(tasks={len(self.task_results)}, runtime={self.total_runtime:.2f}s)"


class TaskRunner:
    """Main runner for executing evaluation tasks.

    This class orchestrates the execution of multiple evaluation tasks
    on a given encoder using specified test data.

    Parameters
    ----------
    encoder : BaseEncoder
        Text encoder to evaluate
    data_loader : BaseDataLoader, optional
        Data loader to use (default: JSONDataLoader)
    device : str, optional
        Device for computation
    verbose : bool, optional
        If True, print progress information

    Attributes
    ----------
    encoder : BaseEncoder
        Text encoder being evaluated
    data_loader : BaseDataLoader
        Data loader instance
    device : str or None
        Computation device
    verbose : bool
        Verbosity flag

    Examples
    --------
    >>> from semeval.core.encoders import SentenceTransformerEncoder
    >>> from semeval.core.runner import TaskRunner
    >>>
    >>> # Create encoder
    >>> encoder = SentenceTransformerEncoder("model-name")
    >>>
    >>> # Run all tasks
    >>> runner = TaskRunner(encoder=encoder, verbose=True)
    >>> result = runner.run("data/test_data.json")
    >>>
    >>> # Get summary
    >>> summary = result.get_summary()
    >>> print(f"Total runtime: {summary['total_runtime']:.2f}s")
    """

    def __init__(
        self,
        encoder: BaseEncoder,
        data_loader: Optional[BaseDataLoader] = None,
        device: Optional[str] = None,
        verbose: bool = False,
        settings: Optional[SemEvalSettings] = None,
    ):
        """Initialize task runner.

        Parameters
        ----------
        encoder : BaseEncoder
            Text encoder
        data_loader : BaseDataLoader, optional
            Data loader (default: JSONDataLoader)
        device : str, optional
            Device override (overrides settings if provided)
        verbose : bool, optional
            Verbose override (overrides settings if provided)
        settings : SemEvalSettings, optional
            Configuration settings. If not provided, loads from default config.
        """
        logger.info("Initializing TaskRunner")
        self.encoder = encoder
        self.data_loader = data_loader or JSONDataLoader()

        # Load settings if not provided (backward compatibility)
        self.settings = settings or load_settings()

        # Allow parameter overrides (for backward compatibility)
        self.device = device if device is not None else self.settings.model.device
        self.verbose = verbose if verbose else self.settings.logging.verbose

        logger.info(
            f"TaskRunner initialized (model: {encoder.model_name}, "
            f"device: {self.device}, verbose: {self.verbose})"
        )

    def _log(self, message: str, level: str = "INFO"):
        """Log a message if verbose.

        Parameters
        ----------
        message : str
            Message to log
        level : str, optional
            Log level (INFO, WARNING, ERROR)
        """
        if self.verbose:
            print(f"[{level}] {message}")

        # Also log to logger
        if level == "ERROR":
            logger.error(message)
        elif level == "WARNING":
            logger.warning(message)
        else:
            logger.debug(message)

    # Short names accepted by the CLI ``--tasks`` option.
    TASK_ALIASES = {
        "ir": "information_retrieval",
        "retrieval": "information_retrieval",
        "similarity": "semantic_similarity",
        "sts": "semantic_similarity",
        "robustness": "linguistic_robustness",
        "arithmetic": "vector_arithmetic",
        "analogy": "vector_arithmetic",
    }

    @classmethod
    def resolve_task_names(cls, names: Optional[List[str]]) -> Optional[List[str]]:
        """Map short task names to registry names; reject unknown ones."""
        if names is None:
            return None
        resolved = []
        for name in names:
            full = cls.TASK_ALIASES.get(name, name)
            if full not in _task_registry():
                valid = sorted(set(_task_registry()) | set(cls.TASK_ALIASES))
                raise TaskConfigError(
                    f"Unknown task name: {name}. Valid names: {', '.join(valid)}",
                    task_name=name,
                )
            resolved.append(full)
        return resolved

    def _build_task(self, task_name: str, task_data: Any):
        """Instantiate a registered task with this runner's settings."""
        task_class = _task_registry()[task_name]
        return task_class(
            encoder=self.encoder,
            task_data=task_data,
            device=self.device,
            verbose=self.verbose,
            batch_size=self.settings.model.batch_size,
        )

    def run(
        self, data_source: str, tasks: Optional[List[str]] = None
    ) -> EvaluationResult:
        """Run the tasks present in the data file.

        Parameters
        ----------
        data_source : str
            Path to test data file
        tasks : list of str, optional
            Task names (or short aliases) to run. Default: every task that is
            present in the data and enabled.

        Returns
        -------
        EvaluationResult
            Aggregated results from all tasks

        Raises
        ------
        DataLoadError
            If data file not found
        DataValidationError
            If data validation fails
        TaskConfigError
            If an unknown task name is requested

        Examples
        --------
        >>> runner = TaskRunner(encoder=encoder, verbose=True)
        >>> result = runner.run("data/test_data.json", tasks=["ir"])
        >>> result.save("results/run.json")
        """
        selected = self.resolve_task_names(tasks)
        self._log("=" * 70)
        self._log("Starting Evaluation")
        self._log("=" * 70)
        logger.info(f"Starting evaluation with data source: {data_source}")
        start_time = time.time()

        self._log(f"Loading test data from: {data_source}")
        try:
            with log_execution_time(logger, "data_loading"):
                test_data = self.data_loader.load(data_source)
        except Exception as e:
            logger.error(f"Failed to load test data from {data_source}: {str(e)}")
            raise

        self._log(f"Model: {self.encoder.model_name}")
        self._log(f"Embedding dimension: {self.encoder.get_embedding_dim()}")
        enabled = test_data.get_enabled_tasks()
        logger.info(
            f"Loaded test data (model: {self.encoder.model_name}, "
            f"dim: {self.encoder.get_embedding_dim()}, enabled_tasks: {', '.join(enabled)})"
        )
        if selected is not None:
            missing = [t for t in selected if t not in enabled]
            if missing:
                self._log(
                    f"Requested tasks not present or not enabled in data: {', '.join(missing)}",
                    level="WARNING",
                )

        task_results: List[TaskResult] = []
        for task_name in _task_registry():
            if task_name not in enabled:
                continue
            if selected is not None and task_name not in selected:
                continue
            title = task_name.replace("_", " ").title()
            self._log("\n" + "=" * 70)
            self._log(f"Running {title} Task")
            self._log("=" * 70)
            logger.info(f"Starting {title} task")
            task = self._build_task(task_name, getattr(test_data.tasks, task_name))
            with log_execution_time(logger, f"{task_name}_task"):
                # Tasks catch their own errors and return status="failed",
                # so a failure is recorded instead of silently dropped.
                result = task.run()
            task_results.append(result)
            logger.info(f"{title} task finished (status: {result.status})")
            if not result.is_success():
                self._log(f"Task failed: {result.error_message}", level="ERROR")

        total_runtime = time.time() - start_time
        self._log("\n" + "=" * 70)
        self._log(f"Evaluation Completed in {total_runtime:.2f}s")
        self._log("=" * 70)
        logger.info(
            f"Evaluation completed in {total_runtime:.2f}s "
            f"(total_tasks: {len(task_results)}, "
            f"successful: {sum(1 for r in task_results if r.is_success())})"
        )

        metadata = test_data.metadata.model_dump()
        metadata["model"] = self.encoder.model_name
        metadata["data_source"] = str(data_source)
        metadata["run"] = run_record(
            self.encoder, data_source, batch_size=self.settings.model.batch_size
        )
        return EvaluationResult(
            metadata=metadata, task_results=task_results, total_runtime=total_runtime
        )

    def run_task(self, task_name: str, data_source: str) -> TaskResult:
        """Run a specific task only.

        Parameters
        ----------
        task_name : str
            Name (or short alias) of the task to run
        data_source : str
            Path to test data file

        Returns
        -------
        TaskResult
            Task execution result

        Raises
        ------
        TaskConfigError
            If task not available in data or unknown task name
        TaskExecutionError
            If the task reports a failure

        Examples
        --------
        >>> runner = TaskRunner(encoder=encoder)
        >>> result = runner.run_task("information_retrieval", "data/test_data.json")
        >>> print(f"NDCG@10: {result.get_metric('cosine-NDCG@10'):.4f}")
        """
        logger.info(f"Running single task: {task_name} (source: {data_source})")
        (resolved,) = self.resolve_task_names([task_name])

        try:
            test_data = self.data_loader.load(data_source)
        except Exception as e:
            logger.error(f"Failed to load test data: {str(e)}")
            raise

        task_data = getattr(test_data.tasks, resolved, None)
        if task_data is None:
            logger.error(f"Task {resolved} not available in test data")
            raise TaskConfigError(
                f"{resolved.replace('_', ' ').title()} task not available in test data",
                task_name=resolved,
            )

        task = self._build_task(resolved, task_data)
        with log_execution_time(logger, f"{resolved}_execution"):
            result = task.run()
        if not result.is_success():
            logger.error(f"Task {resolved} execution failed: {result.error_message}")
            raise TaskExecutionError(
                f"Task execution failed: {result.error_message}", task_name=resolved
            )
        logger.info(f"Task {resolved} completed successfully (status: {result.status})")
        return result
