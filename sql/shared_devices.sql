-- Devices used by more than one customer (DuckDB).
-- Runs on data/geotech.duckdb (built by src/main.py from data/transactions.csv).
-- On its own:  duckdb data/geotech.duckdb -c ".read sql/shared_devices.sql"
SELECT
    device_id,
    COUNT(DISTINCT customer)                                AS n_customers,
    STRING_AGG(DISTINCT customer, ', ' ORDER BY customer)   AS customers,
    STRING_AGG(CAST(tx_id AS VARCHAR), ', ' ORDER BY tx_id) AS tx_ids
FROM transactions
GROUP BY device_id
HAVING COUNT(DISTINCT customer) > 1
ORDER BY n_customers DESC, device_id;
