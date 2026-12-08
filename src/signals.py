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
    raise NotImplementedError
    