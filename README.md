The US 10-year Treasury yield was 5.0% in November 2026, up from a low of 0.6% in July 2020; the 1981 peak was 15.3%. Monthly nominal US Treasury yields at 10-year constant maturity, in percent per year, from the Federal Reserve. This series is a widely used measure of long-term US interest rates.

## Stories from this data

- [Will we ever see a 3% mortgage again?](https://datahub.io/blog/the-1600-mortgage): Millions of Americans are still paying one off. Here is what it took to get rates that low, what it would take to do it again, and where the last ones are hiding.

## Data

`data/monthly.csv` contains `Date` and `Rate`, with history from April 1953. `Rate` is a monthly average yield in percent per year, not a bond price or investment return. `Date` identifies the observation month and is stored as the first day of that month (for example `1953-04-01`); it is not the date of a daily observation.

## Source and licence

Source: [Federal Reserve Board, H.15 Selected Interest Rates](https://www.federalreserve.gov/releases/h15/), also available as [FRED series GS10](https://fred.stlouisfed.org/series/GS10). The package is dedicated by its maintainers under the [Public Domain Dedication and License](https://opendatacommons.org/licenses/pddl/1-0/). Credit the Federal Reserve Board when reusing the data.

## Preparation and upkeep

Updated monthly by `.github/workflows/actions.yml`. The refresh runs the shared DataPressr data gate before committing. A copy of the source download is retained in `archive/`.

```bash
pip install -r scripts/requirements.txt
./scripts/process.sh
python scripts/bond_us_flow.py
```
