# GeoTech account takeover — Data Analyst Intern case study

My answers are in [WRITEUP.md](WRITEUP.md). The Part 1 verdict table is in [APPENDIX.md](APPENDIX.md).

The code covers Parts 1 and 2:
- **Part 1:** flag invalid values, compute the distance and implied speed from each customer's previous transaction, and list devices used by more than one customer (SQL, DuckDB).
- **Part 2:** the shared-device signal.

Part 3 is design only, so it has no code.

## Setup

Python 3.10 or later (tested on 3.12). From the repo root:

Recommended: use a virtual environment, so the packages stay separate from your system Python (on macOS/Linux, activate with `source .venv/bin/activate`).

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

This installs pandas, duckdb and pytest. No API keys are needed.

## Run

```powershell
python src/main.py
```

The script reads `data/transactions.csv`, prints each result and saves it to `output/`:

| file | what it holds |
|---|---|
| `output/quality_flags.csv` | invalid values: latitude/longitude out of range, IP addresses that are not valid |
| `output/travel.csv` | distance (km), time gap (hours) and implied speed (km/h) from the same customer's previous transaction |
| `output/shared_devices.csv` | result of `sql/shared_devices.sql`: devices used by more than one customer |
| `output/shared_device_signal.csv` | Part 2 signal: number of customers who have used the device up to each transaction, and a flag if it is more than 1 |

It also rebuilds `data/geotech.duckdb` from the two CSVs on every run, so the SQL always sees the current data.

How the speed is computed: the haversine distance from the customer's previous transaction, divided by the time between them. A transaction with invalid GPS (#7) gets no distance or speed, and the next transaction is compared with the last one that had valid GPS (#8 is compared with #6). All times are GMT+7, as given in the case.

## Test

```powershell
python -m pytest -q
```

There are 12 tests:
- `tests/test_checks.py` (8): invalid latitude and IP, a valid IP, the flags on the real data, haversine distance, speed from the previous transaction, skipping invalid GPS, and the SQL query.
- `tests/test_signals.py` (4): one customer on a device is not flagged, a second customer is flagged, no future rows are used, and the real data.

## Run the SQL on its own

Run `python src/main.py` once first to build `data/geotech.duckdb`. Then, with the DuckDB CLI:

```powershell
duckdb data/geotech.duckdb -c ".read sql/shared_devices.sql"
```

Or without the CLI, using the duckdb Python package:

```powershell
python -c "import duckdb; print(duckdb.connect('data/geotech.duckdb', read_only=True).execute(open('sql/shared_devices.sql').read()).df())"
```

## Add a new transaction

1. Add a row to `data/transactions.csv` with the same columns:
   - `tx_id`, `customer`
   - `time_gmt7` as `YYYY-MM-DD HH:MM`, in Vietnam time
   - `amount_vnd`, `vendor`, `lat`, `lon`, `ip`, `device_id`
2. Run `python src/main.py` again.

Rows are sorted by time, so a new row can go anywhere in the file. The speed is computed from that customer's previous transaction by time. The shared-device signal counts only transactions up to and including the new one.

## Repository map

```
data/        transactions.csv, customers.csv (copied from the case; data errors kept on purpose)
             geotech.duckdb (built by src/main.py)
src/         checks.py   – Part 1: check_lat_lon, check_ip, quality_flags, haversine_km, add_distance_speed
             signals.py  – Part 2: shared_device_signal
             main.py     – runs everything and writes output/
sql/         shared_devices.sql – devices used by more than one customer (DuckDB)
tests/       unit tests (pytest; pytest.ini adds src/ to the path)
output/      result CSVs from src/main.py
docs/        my working notes per part, progress log, AI-usage log
WRITEUP.md   answers to Parts 1–3, agent flow diagram, assumptions, AI usage
APPENDIX.md  Part 1 verdict table (21 transactions)
```

## Data notes

- I copied the two tables from the case into CSV and checked them against the original PDF. Row #5's device ID is split across a page break in the PDF; the CSV has it joined back together.
- I kept two invalid values on purpose so the code can flag them: #7's latitude (−92.25) and #9's IP (156.33.341.9).
