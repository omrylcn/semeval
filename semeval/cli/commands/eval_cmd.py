"""Evaluation command - run model evaluation."""

import time
from pathlib import Path
from typing import Optional

import typer

from ..utils.output import (
    console,
    create_progress,
    error,
    print_banner,
    success,
    warning,
)


def eval(
    model: str = typer.Option(
        ...,
        "--model",
        "-m",
        help=(
            "Model profile from configs/models.yaml (e.g. 'bilge-1b'), "
            "or a HuggingFace model name / local path"
        ),
    ),
    data: Path = typer.Option(
        ..., "--data", "-d", help="Path to test data JSON file", exists=True
    ),
    output: Path = typer.Option(
        "results/", "--output", "-o", help="Output directory for results"
    ),
    tasks: Optional[str] = typer.Option(
        None,
        "--tasks",
        "-t",
        help="Comma-separated list of tasks (e.g., 'ir,similarity'). Default: all tasks",
    ),
    device: str = typer.Option(
        "auto", "--device", help="Device to use: auto, cpu, cuda, mps"
    ),
    encoder_type: str = typer.Option(
        "sentence-transformer",
        "--encoder",
        "-e",
        help="Encoder type: sentence-transformer or huggingface",
    ),
    trust_remote_code: bool = typer.Option(
        False,
        "--trust-remote-code",
        help="Allow custom model code (ignored for profiles; the profile decides)",
    ),
    batch_size: Optional[int] = typer.Option(
        None,
        "--batch-size",
        "-b",
        min=1,
        help="Encoding batch size (default: from config.yaml / SEMEVAL_MODEL__BATCH_SIZE, else 32)",
    ),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output"),
):
    """Run evaluation on a model with test data.

    Examples:
        # Basic evaluation
        semeval eval --model "model-name" --data test.json

        # Model profile (prompts, dtype and revision from configs/models.yaml)
        semeval eval --model bilge-1b --data test.json

        # Specific tasks only
        semeval eval -m "model-name" -d test.json --tasks "ir,similarity"

    The saved JSON holds every metric, per-item scores and a run record
    (model revision, dtype, prompts, package versions, data hash). Compare
    saved runs with 'semeval compare', write reports with 'semeval report'.
    """
    try:
        # Print banner
        if not verbose:
            print_banner()

        # Create output directory
        output.mkdir(parents=True, exist_ok=True)

        # Lazy import heavy dependencies only when needed
        from semeval.core.encoders import HuggingFaceEncoder, SentenceTransformerEncoder
        from semeval.core.runner import TaskRunner

        # Initialize encoder
        console.print(f"\n📦 Loading model: [bold cyan]{model}[/bold cyan]")

        from semeval.core.model_profiles import (
            DEFAULT_PROFILES_PATH,
            load_encoder,
            load_profiles,
        )

        profiles = load_profiles()
        if not profiles:
            warning(
                f"No model profiles found at {DEFAULT_PROFILES_PATH}; "
                f"'{model}' is loaded as a Hugging Face id or local path."
            )
        with console.status("[bold green]Loading model..."):
            if model in profiles:
                console.print(f"📋 Using model profile: [cyan]{model}[/cyan]")
                encoder = load_encoder(model, device=device)
            elif encoder_type == "sentence-transformer":
                encoder = SentenceTransformerEncoder(
                    model, device=device, trust_remote_code=trust_remote_code
                )
            elif encoder_type == "huggingface":
                encoder = HuggingFaceEncoder(
                    model, device=device, trust_remote_code=trust_remote_code
                )
            else:
                error(f"Unknown encoder type: {encoder_type}")
                raise typer.Exit(code=1)

            embedding_dim = encoder.get_embedding_dim()

        success(f"Model loaded successfully ({embedding_dim} dimensions)")

        # Parse tasks if specified
        task_list = None
        if tasks:
            task_list = TaskRunner.resolve_task_names(
                [t.strip() for t in tasks.split(",") if t.strip()]
            )
            console.print(f"📊 Running tasks: [yellow]{', '.join(task_list)}[/yellow]")
        else:
            console.print("📊 Running all available tasks")

        # Create runner
        from semeval.core.config import load_settings

        settings = load_settings()
        if batch_size is not None:
            settings.model.batch_size = batch_size
        runner = TaskRunner(encoder=encoder, verbose=verbose, settings=settings)

        # Run evaluation with progress bar
        console.print("\n🚀 Starting evaluation...\n")

        start_time = time.time()

        with create_progress() as progress:
            task_id = progress.add_task(
                "[cyan]Running evaluation...", total=None  # Indeterminate
            )

            # Run evaluation
            result = runner.run(str(data), tasks=task_list)

            progress.update(task_id, completed=True)

        elapsed = time.time() - start_time

        # Print results
        console.print("\n✅ [bold green]Evaluation complete![/bold green]")
        console.print(f"⏱️  Total time: [cyan]{elapsed:.2f}s[/cyan]\n")

        # Print summary
        summary = result.get_summary()
        console.print("[bold]📊 Results Summary:[/bold]")

        for task_name, info in summary["tasks"].items():
            console.print(
                f"\n[bold cyan]{task_name.replace('_', ' ').title()}[/bold cyan] "
                f"({info['status']}, {info['runtime']:.1f}s):"
            )
            if info["error"]:
                console.print(f"  [red]{info['error']}[/red]")
            for metric, value in info["metrics"].items():
                # Nested breakdowns and samples are in the saved JSON.
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    continue
                label = metric
                if metric in info["metrics"].get("legacy_threshold_summary", {}):
                    label = f"legacy_threshold/{metric}"
                console.print(f"  {label}: [green]{value:.4f}[/green]")

        # Save results
        output_file = (
            output / f"{encoder.model_name.replace('/', '_')}_{int(time.time())}.json"
        )
        result.save(str(output_file), format="json")

        console.print(f"\n💾 Results saved to: [cyan]{output_file}[/cyan]")

        console.print(
            "\n💡 [dim]Next: 'semeval report <file>' or 'semeval compare <files>'[/dim]"
        )

        failed = [r.task_name for r in result.task_results if not r.is_success()]
        if failed:
            error(f"Failed tasks: {', '.join(failed)}")
            raise typer.Exit(code=1)

    except typer.Exit:
        raise
    except KeyboardInterrupt:
        console.print("\n⚠️  [yellow]Evaluation interrupted by user[/yellow]")
        raise typer.Exit(code=130)
    except Exception as e:
        error(f"{type(e).__name__}: {e}")
        if verbose:
            console.print_exception()
        raise typer.Exit(code=1)
