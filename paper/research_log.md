# Research log

## Research question

Can consumer-adaptive, coordinated multi-horizon procurement with forecast
uncertainty and CVaR improve the cost-risk-emissions trade-off relative to
appropriate baselines? This is a question, not a result or novelty claim.

## Data source

Debanjan Mukherjee, Karuna Kalita, and Subhash Kumar, *Electricity Demand,
Solar and Wind Generation Data of India at 1-hour intervals*, Mendeley Data,
version 2, DOI: [10.17632/y58jknpgs8.2](https://doi.org/10.17632/y58jknpgs8.2).
The provided project description attributes the source data to Grid-India and
the North-Eastern Regional Load Despatch Centre; independently verify the
dataset documentation, licensing, coverage and provenance before research use.

## Decisions and assumptions

- Phase 1 uses Python 3.13, an explicit TOML configuration and a fixed default
  random seed. Direct dependencies are pinned; transitive dependencies are not
  yet locked.
- The existing workbooks remain untouched and outside Git. Their filenames are
  not proof of actual timestamp coverage, timezone, units or regional scope.
- Initial read-only sample: `September 2021.xlsx` has sheets `_osi_config`,
  `Sheet1`, and `Sheet2`. The first three data timestamps shown in `Sheet1`
  are five minutes apart; some cells contain Excel formulas. This observation
  does not establish sampling frequency, coverage, or validity for the full
  workbook or other files. Any later hourly aggregation must be justified and
  documented, rather than assuming the files are already hourly.
- Grid-level demand must not be presented as individual consumer consumption.
  Any derived consumer profiles must be labeled representative or synthetic.
- Prices, emissions factors, access eligibility and regulatory charges are not
  assumed; reliable sources and configurable inputs are required.
- No forecasting, scenarios, optimization, formulations or experiments have
  been implemented or executed yet.

## Results, ablations and limitations

No experimental results or literature-based novelty claims are available.
Record configurations, dataset versions, transformations, actual outputs and
limitations here as work is completed; do not enter hypothetical results as facts.
