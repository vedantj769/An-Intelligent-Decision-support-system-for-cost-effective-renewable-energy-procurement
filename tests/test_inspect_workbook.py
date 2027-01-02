import json
from pathlib import Path
import subprocess
import sys

from openpyxl import Workbook


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "inspect_workbook.py"


def test_inspection_reports_formulas_without_modifying_workbook(tmp_path):
    path = tmp_path / "example.xlsx"
    workbook = Workbook()
    workbook.active.title = "Observations"
    workbook.active.append(["Time", "Value"])
    workbook.active.append(["2021-09-01 00:00:00", "=1+2"])
    workbook.save(path)
    workbook.close()
    original = path.read_bytes()

    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    sheet = json.loads(result.stdout)["sheets"][0]
    assert sheet["name"] == "Observations"
    assert sheet["first_5_rows_first_12_columns"][1][:2] == ["2021-09-01 00:00:00", "=1+2"]
    assert path.read_bytes() == original


def test_inspection_reports_invalid_workbook(tmp_path):
    path = tmp_path / "invalid.xlsx"
    path.write_text("not an Excel file", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )
    assert result.returncode != 0
    assert "Could not inspect" in result.stderr
