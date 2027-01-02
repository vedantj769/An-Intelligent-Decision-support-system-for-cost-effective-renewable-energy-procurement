"""Validate the selected interpreter, dependencies, configuration and data path."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from energy_dss.config import load_config  # noqa: E402
from energy_dss.setup_check import check_python_version, check_requirements  # noqa: E402


def main() -> int:
    errors = check_python_version() + check_requirements(ROOT / "requirements.txt")
    try:
        config = load_config()
    except ValueError as exc:
        errors.append(str(exc))
        config = None

    result = subprocess.run(
        [sys.executable, "-m", "pip", "check"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        errors.append(f"pip check failed: {(result.stdout + result.stderr).strip()}")

    if config is not None:
        if config.raw_data.is_dir():
            count = sum(1 for path in config.raw_data.glob("*.xlsx") if path.is_file())
            print(f"Raw data directory: {config.raw_data} ({count} Excel workbooks)")
            if count == 0:
                print("WARNING: No .xlsx workbooks found; download the dataset before inspection.")
        elif config.raw_data.exists():
            errors.append(f"Raw data path is not a directory: {config.raw_data}")
        else:
            print(f"WARNING: Raw data directory does not exist: {config.raw_data}")
            print("Download the dataset or set ENERGY_DSS_RAW_DATA before inspection.")
        print(f"Processed-data destination: {config.processed_data}")
        print(f"Configured random seed: {config.random_seed}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Setup checks passed with Python {sys.version.split()[0]}; dependencies are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
