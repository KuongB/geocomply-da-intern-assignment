"""Part 1: flag invalid values, compute distance and implied speed,
and run the shared-device SQL query.
Part 2: the shared-device signal (past rows only).
Prints the results and saves them to output/.

Run from the repo root:  python src/main.py
"""

from pathlib import Path

import duckdb
import pandas as pd

from checks import add_distance_speed, quality_flags
from signals import shared_device_signal

ROOT = Path(__file__).resolve().parent.parent
TX_CSV = ROOT / "data" / "transactions.csv"
CUSTOMERS_CSV = ROOT / "data" / "customers.csv"
DB_FILE = ROOT / "data" / "geotech.duckdb"
SQL_FILE = ROOT / "sql" / "shared_devices.sql"
OUT = ROOT / "output"


def build_database(db_file):
    """Load the two CSVs into a fresh DuckDB file (tables: transactions, customers)."""
    Path(db_file).unlink(missing_ok=True)  # start from an empty file each run
    con = duckdb.connect(str(db_file))
    con.execute(f"CREATE TABLE transactions AS SELECT * FROM read_csv('{TX_CSV.as_posix()}')")
    con.execute(f"CREATE TABLE customers AS SELECT * FROM read_csv('{CUSTOMERS_CSV.as_posix()}')")
    con.close()


def run_sql(db_file, sql_file):
    """Run a .sql file on the DuckDB file and return the result as a DataFrame."""
    con = duckdb.connect(str(db_file), read_only=True)
    result = con.execute(Path(sql_file).read_text()).df()
    con.close()
    return result


def main():
    tx = pd.read_csv(TX_CSV)

    flags = quality_flags(tx)
    travel = add_distance_speed(tx).round({"km": 0, "hours": 2, "km_h": 0})

    build_database(DB_FILE)
    shared = run_sql(DB_FILE, SQL_FILE)

    signal = shared_device_signal(tx)

    print("\n=== Invalid values ===")
    print(flags.to_string(index=False))

    print("\n=== Distance and implied speed from the customer's previous transaction ===")
    print(travel.to_string(index=False))

    print("\n=== Devices used by more than one customer ===")
    print("(sql/shared_devices.sql on data/geotech.duckdb)")
    print(shared.to_string(index=False))

    print("\n=== Part 2 signal: device used by more than one customer (past rows only) ===")
    print(signal[signal["flag_shared_device"]].to_string(index=False))

    OUT.mkdir(exist_ok=True)
    flags.to_csv(OUT / "quality_flags.csv", index=False)
    travel.to_csv(OUT / "travel.csv", index=False)
    shared.to_csv(OUT / "shared_devices.csv", index=False)
    signal.to_csv(OUT / "shared_device_signal.csv", index=False)
    print("\nSaved to output/: quality_flags.csv, travel.csv, shared_devices.csv, "
          "shared_device_signal.csv")


if __name__ == "__main__":
    main()
