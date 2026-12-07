data checks

wrongs:
#7 | lat -92.25 | lat must be -90..90 | verdict same, just no location
#9 | ip 156.33.341.9 | 341 > 255 | typo of 156.33.241.9? -> keep cant tell

valid but odd:
#3 | ip ends .0 | unusual for a device | no change
#6 | gps -30.42,-131.57 | middle of the pacific, no shop there | ignore location
#3,5,8,17-20 | same gps point again and again (~38.897,-77.037) | looks fake/default | no change
#11-16,21 | coords with trailing zeros (10.776900) | city centre, not live gps? | no change
#2 | lat 20.837 | typo for 10.837? can't prove | no change, device decides

not errors:
- device ids mac vs uuid (#5,7,9) -> just a different format
- #17 vs #18 same everything except time (20:31 / 20:33) -> not a duplicate
- #20 ip .12 vs .11 -> same network
- all times gmt+7 even abroad -> convert before calling an hour "unusual"
