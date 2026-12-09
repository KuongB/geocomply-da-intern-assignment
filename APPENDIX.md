# Appendix — Part 1 verdicts for all 21 transactions

- **Evidence from the data:** what I read straight from the two tables (usual device, home, repeated devices and IPs, amounts).
- **What the code shows:** results from `output/`, filled in only where the code adds something.
- **Speeds:** from the customer's previous transaction with valid GPS (`output/travel.csv`). Assumption: above 900 km/h (airliner speed) can't be one person.
- **Times:** GMT+7.

Totals: 12 fraud, 8 legit, 1 can't tell.

| # | customer | verdict | confidence | evidence from the data | what the code shows | data error |
|---|---|---|---|---|---|---|
| 1 | Thao | legit | high | Usual device, home, 1M at Tiki. | — | — |
| 2 | Thao | fraud | high | Not her device — the same device appears on Lan's #17–20 and Thao's #8. IP in the 156.33.24x group. Location not that far from home. | SQL: the only device shared between customers. 15 km/h from #1, so a speed check alone would not catch it. | — |
| 3 | Thao | fraud | high | New device (appears again in #10). Far from home, same spot as Lan's #17–20. 3M. | 1,524 km/h from #2. Both rows are fraud, so this only shows the attacker's GPS doesn't add up — not extra evidence for #3. | — |
| 4 | Thao | fraud | medium | New device, used only once. Far away. Same IP as Minh's #15. | — | — |
| 5 | Thao | fraud | medium | New device (UUID). Same far-away spot as #3. IP in the 156.33.24x group. | — | — |
| 6 | Thao | fraud | medium | New device, used only once. Odd, far-away location. IP starts with 173.166, like #4. 3.2M. | 423 km/h from #5. The ocean point is in the valid range, so the code doesn't flag it. | — |
| 7 | Thao | fraud | medium | New device. IP not seen anywhere else. 3.5M at Chanel. Latitude −92 is impossible. Weakest of my fraud calls. | Latitude flagged invalid → no speed for #7. The verdict rests on device, IP and amount. | Latitude −92.25 is outside −90 to 90. The location can't be used; the verdict does not change. |
| 8 | Thao | fraud | high | Same device as #2 and Lan's rows. At 20:42 — right in the middle of Lan's 20:31–20:50 run. | SQL: the shared device. Speed is from #6 (#7's GPS is invalid): 134 km/h — not meaningful. | — |
| 9 | Thao | can't tell | low | Location matches home, like #1. But: new device, a broken IP that starts with 156.33, and 5M is the biggest amount. | IP flagged invalid → can't place it in the 156.33 group. 1,091 km/h from #8: #8 and #9 can't be the same person, but that doesn't say which one is Thao. Still can't tell. | IP 156.33.341.9 is not valid (341 > 255). It may be a typo for 156.33.241.9, but that can't be proven. It stays "can't tell". |
| 10 | Thao | fraud | high | Same device as #3. IP in the 156.33.24x group. Far from home. | — | — |
| 11 | Minh | legit | high | Usual device, home, Grab. | — | — |
| 12 | Minh | legit | high | Usual device. Changi Duty Free is an airport shop, and he travels for work. | 91 km/h from #11 — fits a flight. | — |
| 13 | Minh | legit | high | Usual device, Agoda hotel booking. Same IP as #12 even though the location moved — company VPN? | 509 km/h from #12 (Singapore → Tokyo) — possible by plane. | — |
| 14 | Minh | legit | high | Usual device, back home, same IP as #11. | — | — |
| 15 | Minh | legit | medium | Usual device, home, small Netflix charge (subscription?), no complaint. But the IP is the same as Thao's #4 — unexplained. | 0 km from #14 — same home point. | — |
| 16 | Lan | legit | high | Usual device, home, Circle K. | — | — |
| 17 | Lan | fraud | high | Not her device (the one seen on Thao's account). Far from home. 10k on Steam — a test charge. | SQL: the shared device. 45 km/h from #16, so a speed check alone would not catch it. | — |
| 18 | Lan | fraud | high | Another 10k on Steam, 2 minutes later. | SQL: the shared device. 0 km from #17. | — |
| 19 | Lan | fraud | high | 20k on Steam — the third test. | SQL: the shared device. 0 km from #18. | — |
| 20 | Lan | fraud | high | Disputed by Lan. 4.8M at Apple right after the tests. | SQL: the shared device. The jump to #21 (1,169 km/h) shows whoever made #20 can't be the person at #21. | — |
| 21 | Lan | legit | high | Usual device, home, same IP as #16. Coffee the next morning. | 1,169 km/h from #20 — flagged, but #21 is the legit row. Impossible travel says #20 and #21 aren't the same person, not which one is fraud. | — |

Only two values are invalid (`output/quality_flags.csv`): #7's latitude and #9's IP. Neither changes a verdict.
