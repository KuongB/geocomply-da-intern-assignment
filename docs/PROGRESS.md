# Progress

Checklist and spec per phase. What to do in a session comes from the user's prompt; this file shows where the work stands. Tick boxes and add a "Decided:" line when something is finished.

## Phase 0 — Setup ✅
- [x] `data/transactions.csv`, `data/customers.csv` (wrapped cells re-joined; errors kept)
- [x] `requirements.txt`, `.gitignore`, `output/.gitkeep`
- [x] `CLAUDE.md`, `docs/PROGRESS.md`, `docs/case_notes.md`, `docs/ai_log.md`
- Decided: amounts as integers; times kept in GMT+7.
- [x] CSVs checked against the original PDF: 189/189 transaction cells match in order, customer rows match (only quote characters differ). Row #5 is split across the PDF page break → `-8CCE-F29D2C48B68D` completes #5's device ID.
- Suggested commit: `Set up clean data, session guide and plan`

## Phase 1 — Part 1 code
- [ ] `src/checks.py`
  - `validate_lat_lon(lat, lon) -> list[str]` — lat outside [-90, 90] / lon outside [-180, 180]
  - `validate_ip(ip) -> str` — `"ok"`, `"invalid"` (`ipaddress.ip_address` fails), `"warning: network address (.0)"`
  - `device_id_format(device_id) -> str` — `"MAC"` / `"UUID"` / `"unknown"` (regex; info only, not an error)
  - `haversine_km(lat1, lon1, lat2, lon2) -> float`
  - `add_distance_speed(df) -> df` — per customer, sorted by time: km, hours, km_h from the **previous tx with valid coords**; `impossible_travel = km_h > 900` (assumption: airliner cruise speed)
- [ ] `sql/shared_devices.sql` — DuckDB, reads `data/transactions.csv`: device_id, number of distinct customers, customer list, tx_id list; `HAVING COUNT(DISTINCT customer) > 1`
- [ ] `src/main.py` — prints quality flags, travel table, SQL result; writes `output/quality_flags.csv`, `output/travel.csv`, `output/shared_devices.csv`
- [ ] `tests/test_checks.py` — lat −92 flagged; `156.33.341.9` invalid; `13.32.32.0` warning; normal IP ok; MAC vs UUID; 1° longitude at equator ≈ 111.2 km; same place → speed 0
- [ ] Check output matches "Expected code output" in `docs/case_notes.md`; report any mismatch
- Suggested commit: `Add Part 1 data-quality checks, travel speed and shared-device SQL`

## Phase 2 — Part 1 write-up
- [ ] `APPENDIX.md` — 21-row table: tx, customer, verdict (fraud/legit/can't tell), confidence, main evidence, data-error note
- [ ] `WRITEUP.md` Part 1 — data errors and whether they change verdicts; connections ranked strong/weak; was the Minh freeze right; cite numbers from `output/`
- Suggested commit: `Write Part 1 verdicts and connections`

## Phase 3 — Part 2
- [ ] `src/signals.py`
  - `rule_metrics(flagged, true_pos, total_fraud=200, capacity=300) -> dict` — precision, recall, reviewed = min(flagged, capacity), expected caught = reviewed × precision, effective recall
  - `shared_device_signal(df) -> df` — point in time: distinct customers seen on this device **up to and including this tx** (no future data); flag if > 1
- [ ] `tests/test_signals.py` — A: 10% / 75% / 30 caught; B: 36% / 45% / 90 caught; shared-device on a tiny synthetic table
- [ ] Call `shared_device_signal` in `main.py`, write `output/shared_device_signal.csv`
- [ ] `WRITEUP.md` Part 2 — rule choice, missing info, label bias, new signal (false positives + how a ring adapts)
- Suggested commit: `Add Part 2 rule metrics and shared-device signal`

## Phase 4 — Part 3 (design only, no code)
- [ ] Sentence-by-sentence review of the agent summary for #20
- [ ] Mermaid flowchart: receive case → tools → draft → grounding check → hand-off / result
- [ ] Tools table (≤5): name, input, returns, which summary mistake it prevents; why no maths in the LLM
- [ ] Grounding check: how it works, what it flags in the summary, what it still misses
- [ ] System prompt ≤ 300 words (count it) with output format, never-do list, hand-off rules
- [ ] 3 test cases (one "can't tell") + 2 measures
- Suggested commit: `Write Part 3 agent design`

## Phase 5 — Finalize
- [ ] `README.md` — setup, run, test, repo map
- [ ] Assumptions list in `WRITEUP.md`
- [ ] AI-usage paragraph (user's own words, from `docs/ai_log.md`, incl. one disagreement)
- [ ] Write-up ≤ 3 pages (~1,600 words excl. appendix)
- [ ] Fresh run: `python -m pip install -r requirements.txt`, `python -m pytest -q`, `python src/main.py`
- [ ] No secrets in repo; user makes repo public and pushes
- Suggested commit: `Finalize README, assumptions and AI-usage note`
