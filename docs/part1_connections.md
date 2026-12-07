# Part 1.2 — Connections between the 3 cases

## What links them

Thao #2, #8 and Lan #17–20 all use the same device, A8:20:66:58:8D:41. Two unrelated customers shouldn't share a device. On Sep 19 it goes Lan 20:31, 20:33, 20:36 → Thao 20:42 → Lan 20:50, so one device was working on two people's accounts within 20 minutes. I count this as a strong link, and it's the main one

The device shows up on Thao's account first (#2, Sep 5) and on Lan's only on Sep 19. It isn't either customer's usual device, and Lan disputed #20, which was made on it, so it doesn't look like an innocent shared family phone. The data doesn't say whether the two of them know each other, so I can't fully rule that out

The IPs on Thao #2, #5, #8, #10 and Lan #17–20 all start with 156.33.241 or 156.33.242. They show up only on the bad rows of both customers, never on their normal rows. IPs can be shared or rotated though, so I'd put this at medium, below the device

Thao #3, #5, #8 and Lan #17–20 also have the same GPS point again and again (≈ 38.897, −77.037). It ties the rows together, but the point looks fake, so it doesn't tell me where the fraudster really was. Medium as well

#2 is the only row where A8:20 reports a place other than that point: northern Vietnam, about 90 km from Lan's home and about 1,100 km from Thao's. I can't tell if that location is real, so I'm not building on it

Thao #4 and Minh #15 have the same IP, 173.166.164.121. It's the only exact IP shared between two customers, but it's just one row each, about 2.7 days apart (Sep 10 08:06 → Sep 12 23:50), and nothing else on the two rows matches: different devices, GPS about 8,200 km apart. One IP can be shared by many people, and I can't check who this one belongs to. Weak, but worth asking about

Thao #2 and Lan #20 are both at Apple, but Apple is a very common merchant, so this means almost nothing. Weak

Put together, the group spans three devices. The core (Thao #2, #8 and Lan #17–20) is tied by A8:20 itself. Thao #3, #5 and #10 join only through the GPS point, the 156.33 IPs and BC:3D:85:22:19:BC being on both #3 and #10, so their link to Lan's case is medium, not strong

Thao #4, #6 and #7 don't link to that group: different devices, no 156.33 IP, not the repeated GPS point. #4 and #6 only share the 173.166 start (173.166.164.121 and 173.166.175.121), which is weak, and the same .121 at the end is probably coincidence. So I wouldn't call them a second group. Whether they're the same actor, another one, or several, I can't tell

#9's IP is broken (156.33.341.9) but it starts with 156.33. If it's a typo for 156.33.241.9 it would join the big group. I can't prove that, so I'm not counting it

So,
I think Thao and Lan were hit by the same person or group. The device alone is enough for me.

Minh is probably not part of the Thao/Lan attack. None of its devices, IPs or the GPS point show up on his account, all 5 of his rows are on his own phone, and his phone (3C:22:FB:10:4A:91) never shows up anywhere else. His only link is the IP shared with Thao #4, and #4 doesn't connect to the Thao/Lan group either. Whether #15 has anything to do with whoever did #4, I can't tell.

Note to self: a shared device only proves the same device was used, not who was holding it.

## Was freezing Minh's card right?
I don't think a hard freeze was right.
- All 5 of his transactions are on his usual device.
- His travel rows match what we know (he travels for work): airport shop, hotel booking, then back home.
- #15 is at home, a small amount, and looks like a subscription. He hasn't complained.
- The only odd thing is that #15's IP is the same as Thao's #4. #15 was late on Sep 12, the same day as the freeze, so it was probably what set off the rule. (My guess — the data doesn't say what triggered it.)
- #15 is at home, but not on his home IP (113.161.12.40 on #11 and #14) or his trip IP (103.252.200.14 on #12 and #13). He does use a company VPN, which could explain an unfamiliar IP, but nothing shows #15's IP is that VPN. So it's a possible reason, not a proven one.

Checking #15 was fair. A hard freeze wasn't.
