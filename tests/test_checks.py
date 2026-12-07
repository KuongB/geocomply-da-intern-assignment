from pathlib import Path

import pandas as pd
import pytest

from checks import add_distance_speed, check_ip, check_lat_lon, haversine_km, quality_flags
from main import SQL_FILE, build_database, run_sql

ROOT = Path(__file__).resolve().parent.parent


# ---------- invalid values ----------

def test_invalid_latitude_is_flagged():
    assert check_lat_lon(-92.253425, -12.568422) == ["latitude outside [-90, 90]"]


def test_invalid_ip_is_flagged():
    assert check_ip("156.33.341.9") == "invalid"


def test_normal_ip_is_ok():
    assert check_ip("118.69.35.205") == "ok"


def test_quality_flags_on_real_data():
    tx = pd.read_csv(ROOT / "data" / "transactions.csv")
    flags = quality_flags(tx)
    assert sorted(flags["tx_id"]) == [7, 9]


# ---------- distance and implied speed ----------

def test_one_degree_of_longitude_at_equator():
    assert haversine_km(0, 0, 0, 1) == pytest.approx(111.2, abs=0.1)


def make_tx(rows):
    return pd.DataFrame(rows, columns=["tx_id", "customer", "time_gmt7", "lat", "lon"])


def test_speed_from_previous_tx():
    # 1 degree of longitude at the equator, 1 hour apart
    tx = make_tx([
        (1, "A", "2020-09-01 10:00", 0.0, 0.0),
        (2, "A", "2020-09-01 11:00", 0.0, 1.0),
    ])
    result = add_distance_speed(tx)
    assert result.loc[1, "hours"] == 1
    assert result.loc[1, "km_h"] == pytest.approx(111.2, abs=0.1)


def test_invalid_gps_is_skipped():
    # tx 2 has an impossible latitude, so tx 3 is compared with tx 1
    tx = make_tx([
        (1, "A", "2020-09-01 10:00", 10.0, 106.0),
        (2, "A", "2020-09-01 11:00", -92.0, 0.0),
        (3, "A", "2020-09-01 12:00", 10.0, 106.0),
    ])
    result = add_distance_speed(tx)
    assert pd.isna(result.loc[1, "km_h"])
    assert result.loc[2, "prev_tx_id"] == 1


# ---------- SQL ----------

def test_shared_devices_sql(tmp_path):
    # build a DuckDB file from the real CSVs, then run the query on it
    db = tmp_path / "test.duckdb"
    build_database(db)
    result = run_sql(db, SQL_FILE)
    assert list(result["device_id"]) == ["A8:20:66:58:8D:41"]
    assert result.loc[0, "customers"] == "Lan, Thao"
