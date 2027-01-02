from importlib import metadata

from energy_dss.setup_check import check_python_version, check_requirements


def test_python_version_check():
    assert check_python_version((3, 13, 1)) == []
    assert "3.13" in check_python_version((3, 12, 8))[0]


def test_requirements_reports_missing_and_incorrect_versions(tmp_path, monkeypatch):
    requirements = tmp_path / "requirements.txt"
    requirements.write_text("present==1.0\nmissing==2.0\n", encoding="utf-8")

    def fake_version(name):
        if name == "missing":
            raise metadata.PackageNotFoundError(name)
        return "1.1"

    monkeypatch.setattr(metadata, "version", fake_version)
    errors = check_requirements(requirements)
    assert any("found 1.1" in error for error in errors)
    assert any("not installed" in error for error in errors)


def test_requirements_rejects_unpinned_entries(tmp_path):
    requirements = tmp_path / "requirements.txt"
    requirements.write_text("package>=1.0\n", encoding="utf-8")
    assert "exact package==version" in check_requirements(requirements)[0]
