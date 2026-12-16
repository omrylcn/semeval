"""Model profiles: packaged copy and fallback to the pinned Hugging Face id.

No model weights are loaded or downloaded here.
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from semeval.core import model_profiles

REPO = Path(__file__).resolve().parent.parent


def test_every_profile_pins_hf_id_and_revision():
    for name, profile in model_profiles.load_profiles(
        str(REPO / "configs" / "models.yaml")
    ).items():
        assert profile.get("hf_id"), name
        assert len(profile.get("revision", "")) == 40, name


def test_missing_local_copy_falls_back_to_pinned_hf_id(monkeypatch, tmp_path):
    monkeypatch.setattr(model_profiles, "PROJECT_ROOT", tmp_path)
    monkeypatch.chdir(tmp_path)
    profile = model_profiles.get_profile(
        "bilge-1b", str(REPO / "configs" / "models.yaml")
    )
    assert model_profiles.model_source(profile) == (
        profile["hf_id"],
        profile["revision"],
    )

    (tmp_path / profile["path"]).mkdir(parents=True)
    path, revision = model_profiles.model_source(profile)
    assert Path(path) == tmp_path / profile["path"] and revision is None


def test_hf_profile_keeps_revision(monkeypatch, tmp_path):
    monkeypatch.setattr(model_profiles, "PROJECT_ROOT", tmp_path)
    monkeypatch.chdir(tmp_path)
    profile = {"path": "org/model", "hf_id": "org/model", "revision": "r" * 40}
    assert model_profiles.model_source(profile) == ("org/model", "r" * 40)


def test_load_encoder_passes_hf_id_and_revision(monkeypatch, tmp_path):
    import semeval.core.encoders as encoders

    calls = {}

    class FakeEncoder:
        def __init__(self, path, **kwargs):
            calls.update(path=path, **kwargs)

    monkeypatch.setattr(encoders, "SentenceTransformerEncoder", FakeEncoder)
    monkeypatch.setattr(model_profiles, "PROJECT_ROOT", tmp_path)
    monkeypatch.chdir(tmp_path)
    yaml_path = str(REPO / "configs" / "models.yaml")
    model_profiles.load_encoder(
        "bilge-1b", device="cpu", path=yaml_path, dtype="float32"
    )
    profile = model_profiles.get_profile("bilge-1b", yaml_path)
    assert (
        calls["path"] == profile["hf_id"] and calls["revision"] == profile["revision"]
    )
    assert calls["trust_remote_code"] is True and calls["name"] == "bilge-1b"
    assert str(calls["model_kwargs"]["dtype"]) == "torch.float32"


def test_unknown_profile_names_the_file(tmp_path):
    path = tmp_path / "p.yaml"
    path.write_text("a:\n  path: x\n")
    with pytest.raises(Exception, match="Unknown model profile 'b'"):
        model_profiles.get_profile("b", str(path))


def test_wheel_ships_the_profiles():
    tomllib = pytest.importorskip("tomllib")
    config = tomllib.loads((REPO / "pyproject.toml").read_text())
    include = config["tool"]["hatch"]["build"]["targets"]["wheel"]["force-include"]
    target = include["configs/models.yaml"]
    assert (REPO / "configs" / "models.yaml").exists()
    package_dir = Path(model_profiles.__file__).resolve().parent.parent
    assert package_dir.parent / target == model_profiles._PACKAGED_PROFILES


def test_installed_layout_finds_packaged_profiles(tmp_path):
    """Copy the package as a wheel would install it and import it from there."""
    site = tmp_path / "site"
    shutil.copytree(
        REPO / "semeval", site / "semeval", ignore=shutil.ignore_patterns("__pycache__")
    )
    (site / "semeval" / "configs").mkdir()
    shutil.copy(
        REPO / "configs" / "models.yaml", site / "semeval" / "configs" / "models.yaml"
    )
    code = (
        "import sys; sys.path.insert(0, sys.argv[1]);"
        "from semeval.core import model_profiles as m;"
        "assert m.__file__.startswith(sys.argv[1]), m.__file__;"
        "print(m.DEFAULT_PROFILES_PATH == m._PACKAGED_PROFILES, sorted(m.load_profiles()))"
    )
    out = subprocess.run(
        [sys.executable, "-c", code, str(site)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert out.returncode == 0, out.stderr[-2000:]
    assert out.stdout.startswith("True") and "bilge-1b" in out.stdout


def test_tasks_package_imports_first():
    """`from semeval.tasks import ...` in a fresh interpreter (was circular)."""
    out = subprocess.run(
        [
            sys.executable,
            "-c",
            "from semeval.tasks import TaskResult, InformationRetrieval",
        ],
        cwd=REPO,
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert out.returncode == 0, out.stderr[-2000:]
