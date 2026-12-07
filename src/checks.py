"""Part 1 checks: flag invalid values, and compute distance + implied speed
from each customer's previous transaction."""

import ipaddress
import math

import pandas as pd


def check_lat_lon(lat, lon):
    """Return a list of problems with a GPS point. Empty list = ok."""
    problems = []
    if not -90 <= lat <= 90:
        problems.append("latitude outside [-90, 90]")
    if not -180 <= lon <= 180:
        problems.append("longitude outside [-180, 180]")
    return problems


def check_ip(ip):
    """Return 'ok', or 'invalid' if it is not a real IP address (e.g. 156.33.341.9)."""
    try:
        ipaddress.ip_address(ip)
        return "ok"
    except ValueError:
        return "invalid"


def quality_flags(df):
    """List every invalid value: one row per problem (tx_id, field, value, problem)."""
    rows = []
    for _, tx in df.iterrows():
        for problem in check_lat_lon(tx["lat"], tx["lon"]):
            rows.append({"tx_id": tx["tx_id"], "field": "lat/lon",
                         "value": f"{tx['lat']}, {tx['lon']}", "problem": problem})
        if check_ip(tx["ip"]) == "invalid":
            rows.append({"tx_id": tx["tx_id"], "field": "ip",
                         "value": tx["ip"], "problem": "not a valid IP address"})
    return pd.DataFrame(rows, columns=["tx_id", "field", "value", "problem"])


def haversine_km(lat1, lon1, lat2, lon2):
    """Distance in km between two GPS points (haversine formula, Earth radius 6371 km)."""
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    a = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * 6371 * math.asin(math.sqrt(a))


def add_distance_speed(df):
    """For each transaction: distance (km), time gap (hours) and implied speed (km/h)
    from the same customer's previous transaction.

    A row with invalid GPS gets no numbers and is not used as "previous",
    so the next row is compared with the last row that had valid GPS.
    """
    df = df.copy()
    df["time"] = pd.to_datetime(df["time_gmt7"])  # all times are GMT+7
    df = df.sort_values(["customer", "time"])

    rows = []
    for _, group in df.groupby("customer"):
        prev = None  # last transaction of this customer with valid GPS
        for _, tx in group.iterrows():
            row = {"tx_id": tx["tx_id"], "customer": tx["customer"],
                   "time_gmt7": tx["time_gmt7"], "prev_tx_id": None,
                   "km": None, "hours": None, "km_h": None}

            if check_lat_lon(tx["lat"], tx["lon"]):
                rows.append(row)
                continue

            if prev is not None:
                km = haversine_km(prev["lat"], prev["lon"], tx["lat"], tx["lon"])
                hours = (tx["time"] - prev["time"]).total_seconds() / 3600
                row.update(prev_tx_id=prev["tx_id"], km=km, hours=hours,
                           km_h=km / hours if hours > 0 else None)

            prev = tx
            rows.append(row)

    result = pd.DataFrame(rows)
    result["prev_tx_id"] = result["prev_tx_id"].astype("Int64")
    return result.sort_values("tx_id").reset_index(drop=True)
