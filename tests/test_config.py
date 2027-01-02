from pathlib import Path

import pytest

from energy_dss.config import load_config


def write_config(root: Path, seed: str = "42") -> Path:
    path = root / "project.toml"
    path.write_text(
        f'[project]\nrandom_seed = {seed}\n'
        '[paths]\nraw_data = "raw"\nprocessed_data = "processed"\n',
        encoding="utf-8",
    )
    return path


def test_load_config_resolves_paths_and_environment_override(tmp_path, monkeypatch):
    path = write_config(tmp_path)
    monkeypatch.setenv("ENERGY_DSS_RAW_DATA", "alternate")
    config = load_config(path, root=tmp_path)
    assert config.random_seed == 42
    assert config.raw_data == (tmp_path / "alternate").resolve()
    assert config.processed_data == (tmp_path / "processed").resolve()


@pytest.mark.parametrize("seed", ["-1", "true", '"42"'])
def test_load_config_rejects_invalid_seed(tmp_path, seed):
    path = write_config(tmp_path, seed)
    with pytest.raises(ValueError, match="random_seed"):
        load_config(path, root=tmp_path)


def test_load_config_reports_missing_file(tmp_path):
    with pytest.raises(ValueError, match="Cannot load configuration"):
        load_config(tmp_path / "missing.toml", root=tmp_path)


def test_load_config_reports_missing_fields(tmp_path):
    path = tmp_path / "invalid.toml"
    path.write_text("[project]\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Missing or invalid"):
        load_config(path, root=tmp_path)
