"""Information Retrieval evaluation task implementation.

This module implements the Information Retrieval task which evaluates
a model's ability to rank relevant documents higher than irrelevant ones.
"""

import time
from typing import Any, Dict, List, Optional, Tuple

import torch

from ..core.schemas import InformationRetrievalData
from ..metrics.ir_metrics import aggregate_metrics, compute_ranking_metrics
from ..metrics.similarity_metrics import cosine
from .base import BaseTask, TaskResult

# Relevance grade of a full answer (0 = not, 1 = partly, 2 = fully relevant).
FULL_GRADE = 2


class InformationRetrieval(BaseTask):
    """Information Retrieval evaluation task.

    This task evaluates how well a model can retrieve and rank relevant
    documents given a query.

    Parameters
    ----------
    encoder : BaseEncoder
        Text encoder to use for embeddings
    task_data : InformationRetrievalData
        IR task configuration and test data
    device : str, optional
        Device for computation
    verbose : bool, optional
        If True, print progress information

    Attributes
    ----------
    task_data : InformationRetrievalData
        Task configuration and data

    Examples
    --------
    >>> from semeval.core.encoders import SentenceTransformerEncoder
    >>> from semeval.core.loaders import JSONDataLoader
    >>>
    >>> # Load data
    >>> loader = JSONDataLoader()
    >>> test_data = loader.load("data/test_data.json")
    >>> ir_data = test_data.tasks.information_retrieval
    >>>
    >>> # Create encoder
    >>> encoder = SentenceTransformerEncoder("model-name")
    >>>
    >>> # Run task
    >>> task = InformationRetrieval(encoder=encoder, task_data=ir_data, verbose=True)
    >>> result = task.run()
    >>> print(f"NDCG@10: {result.metrics['ndcg@10']:.4f}")
    """

    def __init__(
        self,
        encoder,
        task_data: InformationRetrievalData,
        device: Optional[str] = None,
        verbose: bool = False,
        batch_size: int = 32,
    ):
        """Initialize Information Retrieval task."""
        super().__init__(encoder, task_data, device, verbose, batch_size)

    def get_task_name(self) -> str:
        """Return task name.

        Returns
        -------
        str
            Task name
        """
        return "information_retrieval"

    def _k_values(self) -> List[int]:
        """All cutoffs requested in the task config."""
        cfg = self.task_data.config
        ks = set(cfg.ndcg_at_k) | set(cfg.mrr_at_k) | set(cfg.map_at_k)
        ks |= set(cfg.precision_at_k or []) | set(cfg.recall_at_k or [])
        return sorted(ks)

    def _evaluate(self) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
        """Encode, search and score every query with the same metric code.

        One code path for every encoder type keeps scores comparable and
        keeps graded relevance (1 vs 2) in NDCG.

        Returns
        -------
        tuple
            (aggregated metrics, per-query records)
        """
        corpus_ids = list(self.task_data.corpus.keys())
        corpus_texts = [self.task_data.corpus[doc_id] for doc_id in corpus_ids]
        query_ids = list(self.task_data.queries.keys())
        query_texts = [self.task_data.queries[qid] for qid in query_ids]

        self._log(f"Encoding corpus ({len(corpus_ids)} documents)...")
        corpus_embeddings = self.encoder.encode(
            corpus_texts,
            convert_to_tensor=True,
            show_progress_bar=self.verbose,
            batch_size=self.batch_size,
            role="document",
        )
        self._log(f"Encoding queries ({len(query_ids)} queries)...")
        query_embeddings = self.encoder.encode(
            query_texts,
            convert_to_tensor=True,
            show_progress_bar=self.verbose,
            batch_size=self.batch_size,
            role="query",
        )

        k_values = self._k_values()
        max_k = max(k_values)
        all_query_metrics = []
        per_query = []
        # Rank the whole corpus (float32 cosine, ties kept in corpus order) so
        # the rank of the first full answer is known even beyond max_k.
        for start in range(0, len(query_ids), 256):
            scores = cosine(
                query_embeddings[start : start + 256], corpus_embeddings
            ).cpu()
            order = torch.sort(scores, dim=1, descending=True, stable=True)
            for row, query_id in enumerate(query_ids[start : start + 256]):
                ranking = [corpus_ids[i] for i in order.indices[row].tolist()]
                relevant_docs = self.task_data.relevant_docs.get(query_id, {})
                metrics = compute_ranking_metrics(
                    retrieved_doc_ids=ranking[:max_k],
                    relevant_doc_ids=relevant_docs,
                    k_values=k_values,
                )
                all_query_metrics.append(metrics)
                full_rank = next(
                    (
                        pos
                        for pos, doc_id in enumerate(ranking, 1)
                        if relevant_docs.get(doc_id, 0) == FULL_GRADE
                    ),
                    None,
                )
                per_query.append(
                    {
                        "id": query_id,
                        "top_ids": ranking[:10],
                        "top_scores": order.values[row, :10].tolist(),
                        "top_grades": [relevant_docs.get(d, 0) for d in ranking[:10]],
                        # Rank of the first grade-2 document; None if the
                        # query has none. "correct" means it is ranked first.
                        "first_full_rank": full_rank,
                        "correct": full_rank == 1,
                        **metrics,
                    }
                )

        aggregated = aggregate_metrics(all_query_metrics)
        # Key names kept from the earlier SentenceTransformers-based output
        # ("cosine-NDCG@10") because reports and comparators read them.
        renamed = {
            f"cosine-{name.upper()}": value for name, value in aggregated.items()
        }
        return renamed, per_query

    def run(self) -> TaskResult:
        """Execute the Information Retrieval evaluation task.

        Returns
        -------
        TaskResult
            Task execution results including metrics

        Raises
        ------
        RuntimeError
            If task execution fails

        Examples
        --------
        >>> task = InformationRetrieval(encoder=encoder, task_data=data)
        >>> result = task.run()
        >>> print(f"Status: {result.status}")
        success
        >>> print(f"NDCG@10: {result.metrics.get('cosine-NDCG@10', 0):.4f}")
        0.9872
        """
        self._log(f"Starting {self.task_data.name}")
        self._log(f"Corpus: {len(self.task_data.corpus)} documents")
        self._log(f"Queries: {len(self.task_data.queries)} queries")

        start_time = time.time()

        try:
            metrics, per_query = self._evaluate()

            runtime = time.time() - start_time

            self._log(f"Evaluation completed in {runtime:.2f}s")

            # Create result
            result = TaskResult(
                task_name=self.get_task_name(),
                status="success",
                metrics=metrics,
                runtime_seconds=runtime,
                item_scores=per_query,
                metadata={
                    "corpus_size": len(self.task_data.corpus),
                    "query_count": len(self.task_data.queries),
                    "total_relevance_judgments": sum(
                        len(docs) for docs in self.task_data.relevant_docs.values()
                    ),
                    "config": self.task_data.config.model_dump(),
                },
            )

            return result

        except Exception as e:
            runtime = time.time() - start_time

            self._log(f"Evaluation failed: {str(e)}", level="ERROR")

            return TaskResult(
                task_name=self.get_task_name(),
                status="failed",
                metrics={},
                runtime_seconds=runtime,
                error_message=str(e),
                metadata={},
            )

    @staticmethod
    def get_export_columns(result: TaskResult) -> Dict[str, Any]:
        """Get IR-specific export columns (None when a cutoff was not computed)."""
        metrics = result.metrics
        columns = {}
        for name in ("ndcg", "mrr", "map", "precision", "recall"):
            value = metrics.get(f"cosine-{name.upper()}@10")
            columns[f"{name}@10"] = None if value is None else round(value, 4)
        return columns

    @staticmethod
    def format_markdown_report(result: TaskResult) -> List[str]:
        """Format IR results as markdown. Cutoffs that were not computed show '-'."""
        import pandas as pd

        metrics = result.metrics
        ks = sorted(
            {int(key.rsplit("@", 1)[1]) for key in metrics if key.startswith("cosine-")}
        )
        rows = []
        for name in ("NDCG", "MRR", "MAP", "PRECISION", "RECALL"):
            row = {"Metric": name}
            for k in ks:
                value = metrics.get(f"cosine-{name}@{k}")
                row[f"@{k}"] = "-" if value is None else f"{value:.4f}"
            rows.append(row)
        return ["#### Ranking Metrics", "", pd.DataFrame(rows).to_markdown(index=False)]
