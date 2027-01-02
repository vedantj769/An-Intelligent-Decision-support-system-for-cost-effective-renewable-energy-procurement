"""Read and validate the project's local configuration."""

from dataclasses import dataclass
import os
from pathlib import Path
import tomllib


PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class ProjectConfig:
    """Paths and reproducibility settings; no energy-system assumptions."""

    random_seed: int
    raw_data: Path
    processed_data: Path


def _resolve_path(root: Path, value: str) -> Path:
    path = Path(value).expanduser()
    return (path if path.is_absolute() else root / path).resolve()


def load_config(
    config_path: Path | None = None, *, root: Path = PROJECT_ROOT
) -> ProjectConfig:
    """Load TOML configuration; relative paths are resolved from the project root.

    ENERGY_DSS_CONFIG selects the TOML file unless config_path is supplied.
    ENERGY_DSS_RAW_DATA overrides the configured raw-data location.
    """
    root = root.resolve()
    selected = config_path if config_path is not None else Path(
        os.environ.get("ENERGY_DSS_CONFIG", "configs/project.toml")
    )
    selected = _resolve_path(root, str(selected))
    try:
        with selected.open("rb") as file:
            data = tomllib.load(file)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ValueError(f"Cannot load configuration {selected}: {exc}") from exc

    try:
        seed = data["project"]["random_seed"]
        raw_data = os.environ.get("ENERGY_DSS_RAW_DATA", data["paths"]["raw_data"])
        processed_data = data["paths"]["processed_data"]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"Missing or invalid configuration field: {exc}") from exc

    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("project.random_seed must be a non-negative integer")
    for name, value in (("raw_data", raw_data), ("processed_data", processed_data)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"paths.{name} must be a non-empty path string")

    return ProjectConfig(
        random_seed=seed,
        raw_data=_resolve_path(root, raw_data),
        processed_data=_resolve_path(root, processed_data),
    )
