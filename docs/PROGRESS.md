# Progress

Checklist and spec per phase. What to do in a session comes from the user's prompt; this file shows where the work stands. Tick boxes and add a "Decided:" line when something is finished.

## Phase 0 — Setup ✅
- [x] `data/transactions.csv`, `data/customers.csv` (wrapped cells re-joined; errors kept)
- [x] `requirements.txt`, `.gitignore`, `output/.gitkeep`
- [x] `CLAUDE.md`, `docs/PROGRESS.md`, `docs/case_notes.md`, `docs/ai_log.md`
- [x] CSVs checked against the original PDF: 189/189 transaction cells match in order, customer rows match (only quote characters differ). Row #5 is split across the PDF page break → `-8CCE-F29D2C48B68D` completes #5's device ID.
- Decided: amounts as integers; times kept in GMT+7.

## Phase 1 — Part 1 ✅
- [x] Notes: `docs/part_1/part1_verdicts.md` (verdicts; "why" by eye + "what the code shows"), `docs/part_1/part1_data_checks.md`, `docs/part_1/part1_connections.md`
- [x] `src/checks.py` — `check_lat_lon`, `check_ip`, `quality_flags`, `haversine_km`, `add_distance_speed` (km, hours, km_h from the customer's previous tx with valid GPS)
- [x] `sql/shared_devices.sql` — devices used by more than one customer; runs on `data/geotech.duckdb`, also on its own (`duckdb data/geotech.duckdb -c ".read sql/shared_devices.sql"`)
- [x] `src/main.py` — `build_database` (CSVs → fresh `data/geotech.duckdb`, same bytes every run), `run_sql`; writes `output/quality_flags.csv`, `output/travel.csv`, `output/shared_devices.csv`
- [x] `tests/test_checks.py` (8 tests, all pass)
- Results: invalid #7 (latitude), #9 (IP); km/h above 900 only on #3 (1,524), #9 (1,091), #21 (1,169); #13 = 509, #6 = 423; SQL → only A8:20 (Lan, Thao: 2, 8, 17–20). No verdict changed.
- Decided: the 900 km/h line (airliner speed) is applied when reading the output, as a stated assumption.
- Decided: #7's GPS is invalid, so #7 gets no speed and #8 is compared with #6.
- Open (2026-12-08): `data/geotech.duckdb` was not byte-identical in 2 of 6 runs of `main.py`, so git may sometimes show it as changed.

## Phase 2 — Part 1 write-up
- [ ] `APPENDIX.md` — 21-row verdict table from `docs/part_1/part1_verdicts.md` (verdict, confidence, evidence, data-error note)
- [ ] `WRITEUP.md` Part 1 — data errors and whether they change verdicts; connections ranked strong/weak; was the Minh freeze right; cite numbers from `output/`

## Phase 3 — Part 2 (code ✅, draft ✅, write-up pending)
- [x] Draft: `docs/part_2/part2_rule_choice.md` — 2.1 choose a rule (precision/recall at 300 reviews, missing info, customer-report labels), 2.2 add a signal (signal, why neither rule catches it, false positives, how a ring adapts)
- [x] `src/signals.py` — `shared_device_signal(df)`: distinct customers seen on this device **up to and including this tx** (past rows only, no threshold); flag if > 1
- [x] `tests/test_signals.py` (4 tests: one customer per device, second customer flagged, no future data, real data); 12/12 pass with Part 1
- [x] `main.py` calls the signal and writes `output/shared_device_signal.csv`
- [ ] `rule_metrics` not coded: the 2.1 numbers are worked by hand in the draft (decide: code it or drop it)
- [ ] `WRITEUP.md` Part 2 — move the draft in and trim it (draft ≈ 490 + 230 words; Part 2's share of ~1,600 is ~400)
- Results: the signal flags #8, #17–20; not #2 (when #2 happened only Thao had used A8:20).
- Decided: rule B for analyst review, the remaining 50 reviews on A alerts; A should not freeze cards on its own.
- Decided: signal = device used by more than one customer (no threshold; it is the link between the cases). Other candidates were tested on the 21 rows and not used.
- Decided: no claims about rule A on our data (no IP country). 2.2 says B misses #8 and #17–19; whether B flags #20 depends on what "new device" means.
- Open: 2.1 says "both" adds "0 to 5" frauds; the minimum is about 2, because at least 60 of A's 150 frauds are not in B.
- Open: 2.1 "the case does not say how confirms fraud" is missing "GeoTech".

## Phase 4 — Part 3 (design only, no code)
- [ ] Sentence-by-sentence review of the agent summary for #20
- [ ] Mermaid flowchart: receive case → tools → draft → grounding check → hand-off / result
- [ ] Tools table (≤5): name, input, returns, which summary mistake it prevents; why no maths in the LLM
- [ ] Grounding check: how it works, what it flags in the summary, what it still misses
- [ ] System prompt ≤ 300 words (count it) with output format, never-do list, hand-off rules
- [ ] 3 test cases (one "can't tell") + 2 measures

## Phase 5 — Finalize
- [ ] `README.md` — setup, run, test, run the SQL on its own, repo map
- [ ] Assumptions list in `WRITEUP.md`
- [ ] AI-usage paragraph (user's own words, from `docs/ai_log.md`, incl. one disagreement)
- [ ] Write-up ≤ 3 pages (~1,600 words excl. appendix)
- [ ] Fresh run: `python -m pip install -r requirements.txt`, `python -m pytest -q`, `python src/main.py`
- [ ] No secrets in repo; user makes repo public and pushes
