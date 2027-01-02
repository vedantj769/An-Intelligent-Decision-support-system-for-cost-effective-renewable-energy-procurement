# Renewable energy procurement decision-support system

Research-oriented project for consumer-adaptive, multi-horizon renewable energy
procurement. The intended approach combines forecasting, uncertainty scenarios,
and cost-risk-emissions optimization. The system is **not yet implemented**:
this repository currently contains only the Phase 1 foundation.

## Current status and TODO

- [x] Inventory existing local files; preserve the supplied workbooks.
- [x] Add Python 3.13 setup, configuration, dependency checks and initial tests.
- [x] Add a read-only workbook inspection utility.
- [ ] Inspect and document all workbooks, actual coverage, units, timestamps,
  licensing and provenance; verify duplicates and missing values.
- [ ] Clean and validate data, logging every transformation.
- [ ] Develop clearly labeled representative consumer profiles.
- [ ] Implement chronological baseline and advanced forecasting; prevent leakage.
- [ ] Generate uncertainty scenarios and implement procurement baselines.
- [ ] Implement deterministic and stochastic CVaR optimization, storage and
  coordinated rolling-horizon decisions.
- [ ] Run reproducible experiments, evaluation, ablations and sensitivity studies.
- [ ] Build the FastAPI backend and Streamlit dashboard.
- [ ] Add PostgreSQL, deployment preparation, full tests and paper preparation.

Approval is required before proceeding to the next major phase. Workbooks are
not customer meter data; do not infer units, timezone or actual coverage from
filenames. No experimental metrics or optimization results have been produced.
In an initial sample of `September 2021.xlsx`, consecutive displayed timestamps
are five minutes apart and some cells are formulas. This does not establish
the frequency or coverage of the entire dataset.

## Layout

- `src/energy_dss/`: configuration and setup checks; future domain packages.
- `scripts/`: setup validation and read-only workbook inspection.
- `configs/`: default project configuration.
- `data/`: raw, processed, synthetic and external data locations, ignored by Git.
- `Electricity Demand, Solar and Wind Generation Data/`: existing local raw
  workbooks, ignored by Git and not automatically copied or modified.
- `notebooks/`, `experiments/`, `paper/`, `tests/`: research and test workspace.
- Backend, frontend, database and domain-specific packages will be added when
  their respective functionality is implemented, not as empty implementations.

## Windows setup (PowerShell, from the project root)

Install Python 3.13 from python.org and ensure the Windows Python launcher
(`py`) is available. If a virtual environment already exists, confirm it uses
Python 3.13; do not replace it without first checking its contents.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts\check_setup.py
.\.venv\Scripts\python.exe -m pytest
```

Activation is not necessary. `requirements.txt` contains only Phase 1 direct
dependencies, pinned to exact versions; transitive dependencies are not yet
locked. Later phases will introduce the remaining requested stack as needed.
After installing, `pip check` is also run by the setup script.

Expected: setup reports Python 3.13 and consistent dependencies; pytest reports
all tests passed. A missing raw-data folder is a **warning** because workbooks
are excluded from Git. Obtain the cited dataset separately and verify its terms.

## Configuration and dataset inspection

Default settings are in `configs/project.toml`. Relative paths are resolved
against the repository root, not the current shell directory. The process
environment can override the raw-data folder or select another TOML file:

```powershell
$env:ENERGY_DSS_RAW_DATA = 'C:\path\to\workbooks'
$env:ENERGY_DSS_CONFIG = 'configs\project.toml'
.\.venv\Scripts\python.exe scripts\check_setup.py
```

`.env.example` documents optional names; `.env` files are **not** loaded
automatically. Never put secrets in source control. To inspect one workbook:

```powershell
.\.venv\Scripts\python.exe scripts\inspect_workbook.py 'Electricity Demand, Solar and Wind Generation Data\September 2021.xlsx'
```

The JSON output lists sheet names, reported worksheet dimensions, and at most
the first five rows and twelve columns of each sheet. Excel's reported dimensions
can be inaccurate. This is a sample, not a completeness or coverage assessment;
formulas are shown rather than evaluated. Inspection is read-only and does not
clean, fill, deduplicate or transform data.

Dataset: Mukherjee, Kalita and Kumar, Mendeley Data, version 2,
[DOI 10.17632/y58jknpgs8.2](https://doi.org/10.17632/y58jknpgs8.2).
See [research log](paper/research_log.md) for assumptions and open questions.

## Troubleshooting

- `py -3.13` not found: install Python 3.13 and the Python launcher, then open a
  new terminal; check with `py -0p`.
- Missing or mismatched dependencies: rerun the `pip install -r requirements.txt`
  command with the project's `.venv` interpreter, then rerun the setup check.
- Missing workbooks: download them separately or set `ENERGY_DSS_RAW_DATA`;
  update the inspection command to point to a real workbook.
- TOML errors: correct `configs/project.toml` or the file selected by
  `ENERGY_DSS_CONFIG`; the check reports the offending configuration path.
- Large files or damaged Excel workbooks: inspect one at a time; failures must
  be investigated rather than silently skipping files.
