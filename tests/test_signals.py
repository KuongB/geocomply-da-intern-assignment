from pathlib import Path

import pandas as pd

from signals import shared_device_signal

ROOT = Path(__file__).resolve().parent.parent


def make_tx(rows):
    return pd.DataFrame(rows, columns=["tx_id", "customer", "time_gmt7", "device_id"])


# ---------- shared-device signal ----------

def test_one_customer_on_a_device_is_not_flagged():
    tx = make_tx([
        (1, "A", "2020-09-01 10:00", "D1"),
        (2, "A", "2020-09-02 10:00", "D1"),
    ])
    result = shared_device_signal(tx)
    assert list(result["n_customers_on_device"]) == [1, 1]
    assert not result["flag_shared_device"].any()


def test_second_customer_on_a_device_is_flagged():
    tx = make_tx([
        (1, "A", "2020-09-01 10:00", "D1"),
        (2, "B", "2020-09-01 11:00", "D1"),
    ])
    result = shared_device_signal(tx)
    assert list(result["n_customers_on_device"]) == [1, 2]
    assert list(result["flag_shared_device"]) == [False, True]


def test_no_future_data():
    # rows given out of time order: A uses D1 first, B later.
    # A's row must not be flagged, because B had not used D1 yet.
    tx = make_tx([
        (2, "B", "2020-09-05 10:00", "D1"),
        (1, "A", "2020-09-01 10:00", "D1"),
    ])
    result = shared_device_signal(tx)
    assert list(result["tx_id"]) == [1, 2]
    assert list(result["flag_shared_device"]) == [False, True]


def test_shared_device_signal_on_real_data():
    tx = pd.read_csv(ROOT / "data" / "transactions.csv")
    result = shared_device_signal(tx)
    flagged = result.loc[result["flag_shared_device"], "tx_id"]
    assert sorted(flagged) == [8, 17, 18, 19, 20]
