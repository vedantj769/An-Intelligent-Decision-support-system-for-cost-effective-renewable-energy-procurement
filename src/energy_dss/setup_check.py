"""Checks for the Phase 1 Python environment and installed dependencies."""

from importlib import metadata
from pathlib import Path
import re
import sys


def check_python_version(version: tuple[int, ...] | None = None) -> list[str]:
    """Return an actionable error unless the interpreter is Python 3.13."""
    version = version if version is not None else sys.version_info
    if version[:2] != (3, 13):
        return [f"Python 3.13 is required; found {version[0]}.{version[1]}."]
    return []


def check_requirements(path: Path) -> list[str]:
    """Check all direct, exactly pinned requirements against installed versions."""
    errors: list[str] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        return [f"Cannot read requirements {path}: {exc}"]

    for number, line in enumerate(lines, start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.fullmatch(r"([A-Za-z0-9][A-Za-z0-9_.-]*)==([A-Za-z0-9][A-Za-z0-9_.+-]*)", line)
        if match is None:
            errors.append(f"{path}:{number}: expected an exact package==version pin")
            continue
        name, expected = match.groups()
        try:
            installed = metadata.version(name)
        except metadata.PackageNotFoundError:
            errors.append(f"{name}=={expected} is not installed")
            continue
        if installed != expected:
            errors.append(f"{name}=={expected} required; found {installed}")
    return errors
