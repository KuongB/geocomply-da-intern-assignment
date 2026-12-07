# Part 1 — Data checks

## Clearly wrong values
| # | field | value | problem | effect on the verdict |
|---|---|---|---|---|
| 7 | latitude | −92.25 | Latitude must be between −90 and 90. | None — the verdict stays; the location just can't be used. |
| 9 | IP | 156.33.341.9 | 341 is above 255. Possibly a typo for 156.33.241.9. | Keeps #9 at "can't tell". |

## Valid but odd
| # | what | why it looks odd | effect on the verdict |
|---|---|---|---|
| 3 | IP ends in .0 | Unusual for a device. | No change. |
| 6 | GPS −30.42, −131.57 | Middle of the Pacific — no shop there. | Location ignored. |
| 3, 5, 8, 17–20 | The same GPS point again and again (≈ 38.897, −77.037) | Looks fake or like a default value. | No change. |
| 11–16, 21 | Coordinates with trailing zeros (e.g. 10.776900) | Looks like a city-centre point, maybe not live GPS. | No change. |
| 2 | Latitude 20.837 | Could be a typo for 10.837, but there's no way to prove it. | No change — the device decides. |

## Not errors
- **Device IDs:** MAC on most rows, UUID on #5, #7, #9 — just a different format.
- **#17 vs #18:** identical except the time (20:31 vs 20:33) — not a duplicate.
- **#20's IP ends in .12, #17–19 in .11** — same network.
- **All times are GMT+7, even abroad** — convert before calling an hour "unusual".
