"""Model profiles: how each evaluated model is loaded and prompted.

Profiles live in ``configs/models.yaml``. Loading a model through a profile
guarantees the same instruction prefixes and load options on every run.

In a source checkout the repository file is used. An installed wheel carries
a copy at ``semeval/configs/models.yaml``.
"""

from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import yaml

from .exceptions import ModelLoadError
from .logging import get_logger

logger = get_logger("semeval")

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
_REPO_PROFILES = PROJECT_ROOT / "configs" / "models.yaml"
_PACKAGED_PROFILES = Path(__file__).resolve().parent.parent / "configs" / "models.yaml"
DEFAULT_PROFILES_PATH = (
    _REPO_PROFILES if _REPO_PROFILES.exists() else _PACKAGED_PROFILES
)

_DTYPES = ("float32", "float16", "bfloat16")


def load_profiles(path: Optional[str] = None) -> Dict[str, Dict[str, Any]]:
    """Read all model profiles from YAML.

    Returns ``{}`` when no path is given and the default file is missing;
    plain model names still work then.
    """
    profiles_path = Path(path) if path else DEFAULT_PROFILES_PATH
    if path is None and not profiles_path.exists():
        return {}
    with open(profiles_path, encoding="utf-8") as f:
        profiles = yaml.safe_load(f) or {}
    for name, profile in profiles.items():
        if "path" not in profile:
            raise ModelLoadError(f"Profile '{name}' has no 'path'", model_name=name)
        dtype = profile.get("dtype", "float32")
        if dtype not in _DTYPES:
            raise ModelLoadError(
                f"Profile '{name}' has unknown dtype '{dtype}'", model_name=name
            )
    return profiles


def get_profile(name: str, path: Optional[str] = None) -> Dict[str, Any]:
    """Return one profile by name."""
    profiles = load_profiles(path)
    if name not in profiles:
        where = path or DEFAULT_PROFILES_PATH
        raise ModelLoadError(
            f"Unknown model profile '{name}' in {where}. "
            f"Available: {', '.join(profiles) or 'none'}",
            model_name=name,
        )
    return profiles[name]


def _local_copy(model_path: str) -> Optional[Path]:
    """Existing local folder for ``model_path``, if any."""
    path = Path(model_path)
    candidates = (
        [path] if path.is_absolute() else [PROJECT_ROOT / path, Path.cwd() / path]
    )
    return next((p for p in candidates if p.exists()), None)


def resolve_model_path(model_path: str) -> str:
    """Resolve a relative local path against the project root (or cwd).

    Hugging Face ids (``org/name``) that do not exist locally are returned
    unchanged.
    """
    local = _local_copy(model_path)
    return str(local) if local is not None else model_path


def model_source(profile: Dict[str, Any]) -> Tuple[str, Optional[str]]:
    """Where to load a profile's weights from: ``(path_or_hf_id, revision)``.

    A local copy is used when it exists; its revision is not checked, so
    ``None`` is returned. Otherwise the pinned Hugging Face id and revision
    are used, so a reader without the local copy loads the same weights.
    """
    local = _local_copy(profile["path"])
    if local is not None:
        return str(local), None
    hf_id = profile.get("hf_id") or profile["path"]
    if hf_id != profile["path"]:
        logger.warning(
            f"Local copy '{profile['path']}' not found; loading '{hf_id}' "
            f"at revision {profile.get('revision')}"
        )
    return hf_id, profile.get("revision")


def load_encoder(
    name: str,
    device: Optional[str] = None,
    path: Optional[str] = None,
    dtype: Optional[str] = None,
):
    """Build a SentenceTransformerEncoder from a profile.

    ``dtype`` overrides the profile's dtype for a single load, for example to
    compare float16 against float32 before changing the profile.
    """
    import torch

    from .encoders import SentenceTransformerEncoder

    profile = get_profile(name, path)
    dtype_name = dtype or profile.get("dtype", "float32")
    if dtype_name not in _DTYPES:
        raise ModelLoadError(f"Unknown dtype '{dtype_name}'", model_name=name)
    model_path, revision = model_source(profile)
    return SentenceTransformerEncoder(
        model_path,
        device=device,
        trust_remote_code=bool(profile.get("trust_remote_code", False)),
        prompts=profile.get("prompts") or {},
        model_kwargs={"dtype": getattr(torch, dtype_name)},
        max_seq_length=profile.get("max_seq_length"),
        name=name,
        revision=revision,
    )
