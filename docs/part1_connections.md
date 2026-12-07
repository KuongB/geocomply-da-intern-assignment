# Part 1.2 — Are the three cases connected?

## Links
| strength | link | rows | why | what the code shows |
|---|---|---|---|---|
| **Strong** | Same device `A8:20:66:58:8D:41` | Thao #2, #8 · Lan #17–20 | Two unrelated customers shouldn't share a device. On Sep 19 it goes Lan 20:31, 20:33, 20:36 → Thao 20:42 → Lan 20:50: one device on two accounts within 20 minutes. It's the main link. | SQL: the **only** device used by more than one customer (`output/shared_devices.csv`). |
| Medium | IPs `156.33.241.x` / `156.33.242.x` | Thao #2, #5, #8, #10 · Lan #17–20 | Only on the bad rows of both customers, never on their normal rows. IPs can be shared or rotated, so below the device. | — |
| Medium | Same GPS point (≈ 38.897, −77.037) | Thao #3, #5, #8 · Lan #17–20 | Ties the rows together, but the point looks fake, so it doesn't say where the fraudster really was. | #2 → #3 implies 1,524 km/h: A8:20 in northern Vietnam, then BC:3D at this point 8.8 h later. Either the GPS is faked or more than one person is involved. |
| Weak | Same IP `173.166.164.121` | Thao #4 · Minh #15 | The only exact IP shared between two customers, but one row each, ~2.7 days apart (Sep 10 08:06 → Sep 12 23:50), different devices, GPS ~8,200 km apart. One IP can be shared by many people, and I can't check who this one belongs to. Worth asking about. | — |
| Weak | Apple purchases | Thao #2 · Lan #20 | A very common merchant; means almost nothing. | — |

## Is it a shared family phone?
Probably not. A8:20 shows up on Thao's account first (#2, Sep 5) and on Lan's only on Sep 19. It isn't either customer's usual device, and Lan disputed #20, which was made on it. The data doesn't say whether the two know each other, so I can't fully rule it out.

## How the rows group
| group | rows | tied by | strength |
|---|---|---|---|
| Core | Thao #2, #8 · Lan #17–20 | the device A8:20 itself | strong |
| Joined | Thao #3, #5, #10 | the GPS point, the 156.33 IPs, and BC:3D:85:22:19:BC on both #3 and #10 | medium |
| Not linked | Thao #4, #6, #7 | nothing: different devices, no 156.33 IP, not the GPS point. #4 and #6 only share the 173.166 start (`.164.121` / `.175.121`); the same `.121` ending is probably coincidence, so not a second group | can't tell who did them |
| Not counted | Thao #9 | its IP is broken (`156.33.341.9`) but starts with 156.33; if it's a typo for 156.33.241.9 it would join. Can't prove it | — |

Not building on: #2 is the only row where A8:20 reports a place other than the GPS point — northern Vietnam, about 90 km from Lan's home and 1,100 km from Thao's. Can't tell if it's real.

## Conclusion
- **Thao and Lan were hit by the same person or group.** The device alone is enough for me.
- **Minh is probably not part of the Thao/Lan attack.** None of its devices, IPs or the GPS point show up on his account, and all 5 of his rows are on his own phone, which never shows up anywhere else (the SQL lists only A8:20). His only link is the IP shared with Thao #4, and #4 doesn't connect to the Thao/Lan group either. Whether #15 has anything to do with whoever did #4, I can't tell.
- **Note to self:** a shared device only proves the same device was used, not who was holding it.

## Was freezing Minh's card right?
**No — checking #15 was fair, a hard freeze wasn't.**

| point | from the data | what the code shows |
|---|---|---|
| Device | All 5 of his transactions are on his usual device. | — |
| Travel | Matches what we know (he travels for work): airport shop, hotel booking, then back home. | #12 → #13 (Singapore → Tokyo) is 5,298 km in 10.4 h = 509 km/h, possible by plane. None of his rows is above 900 km/h. |
| #15 | At home, a small amount, looks like a subscription. He hasn't complained. | 0 km from #14 — the same home point. |
| The odd part | #15's IP is the same as Thao's #4. #15 was late on Sep 12, the day of the freeze, so it was probably what set off the rule (my guess — the data doesn't say). | — |
| VPN? | #15 is not on his home IP (113.161.12.40, #11 and #14) or his trip IP (103.252.200.14, #12 and #13). He does use a company VPN, which could explain an unfamiliar IP, but nothing shows #15's IP is that VPN — a possible reason, not a proven one. | — |

Speeds come from `output/travel.csv` (distance from the customer's previous row with valid GPS ÷ time). Assumption: above 900 km/h (airliner speed) can't be one person.
