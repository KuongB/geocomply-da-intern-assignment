import pandas as pd


def shared_device_signal(df):
    """For each transaction, count the different customers who have used this
    device up to and including this transaction (past rows only, no future data).
    Flag the transaction if the count is more than 1.

    Input: transactions with tx_id, customer, time_gmt7, device_id.
    Returns: one row per transaction, sorted by tx_id, with columns
        tx_id, customer, time_gmt7, device_id,
        n_customers_on_device (int), flag_shared_device (bool).
    """
    df = df.copy()
    df["time"] = pd.to_datetime(df["time_gmt7"])  # all times are GMT+7
    df = df.sort_values(["time", "tx_id"])  # tx_id breaks ties

    customers_seen = {}  # device_id -> customers who have used it so far
    counts = []
    for _, tx in df.iterrows():
        seen = customers_seen.setdefault(tx["device_id"], set())
        seen.add(tx["customer"])
        counts.append(len(seen))

    result = df[["tx_id", "customer", "time_gmt7", "device_id"]].copy()
    result["n_customers_on_device"] = counts
    result["flag_shared_device"] = result["n_customers_on_device"] > 1
    return result.sort_values("tx_id").reset_index(drop=True)
    