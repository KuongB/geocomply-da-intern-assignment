# Part 2.1 Choose a rule (draft)

Recall is the share of the ~200 daily frauds that a rule flags

Precision is the share of its alerts that are fraud

With 300 reviews a day, a rule reaches its recall only if all its alerts are reviewed, so precision decides how many frauds are actually found

Rule A: precision 150/1,500 = 10%, recall 150/200 = 75%. But 1,500 alerts is five times what the team can review. Reviewing 300 at 10% finds about 30 frauds, so the recall we actually get is 15%. ASSUMPTION: the 300 are picked at random

Rule B: precision 90/250 = 36%, recall 90/200 = 45%. All 250 alerts can be reviewed within the 300 limit, so all 90 frauds are found and the recall we actually get is 45%: three times as many frauds as A, with fewer reviews

Both: review all of B, then use the remaining 50 reviews on A alerts that B did not flag. That adds about 0 to 5 frauds (10% of 50). Choosing neither would mean not using B, even though 36% of its alerts are fraud, compared with 0.4% of all transactions

**My pick**: B, plus A for the remaining 50 reviews. A should not freeze cards on its own: 90% of its alerts, ~1,350 customers a day, are not fraud, and in Part 1 Minh's card was frozen although his transactions look like his own.

What could change this: 
- how many transactions both rules flag and how many of B's 90 frauds A also flags, which decides what the remaining 50 reviews add
- the money each rule saves, not just the count
- the cost of a false alarm
- the cost of one review
- how reliable the fraud labels are.

"how relying on customer reports for “confirmed fraud” could mislead you"

ASSUMPTION: "confirmed fraud" means fraud a customer reported. the case does not say how confirms fraud. If so, the precision and recall above do not measure how much fraud each rule catches, only how much reported fraud it catches. 

In Part 1, Lan disputed the 4,800,000 VND charge (#20) but not the three 10,000–20,000 VND test charges just before it (#17–19), and Thao reported "a huge amount" without saying which transactions, so her fraud cannot be labelled correctly.

This can mislead the choice between A and B. 
- When a rule flags a fraud that nobody reported, the alert is counted as a false alarm. 
- B only flags purchases above 3× the customer's average, the kind customers notice, so its frauds are more likely to be reported and its 36% is less affected. 
- A flags transactions of any amount, so small frauds it catches may never be reported and are counted as false alarms: A's real precision may be higher than 10%.
- The 200 total also comes from reports, so the real recall of both rules is uncertain. 

# Part 2.2 Add a signal (draft)

Signal: a device used by more than one customer. For each transaction, count the different customers who have used this device up to and including this transaction, and flag it if the count is more than 1. It uses only past rows, so it can run when the transaction happens, and it needs no threshold

From Part 1: device A8:20:66:58:8D:41 was used on Thao's account (#2, #8) and Lan's (#17–20), the only device shared between customers. The signal flags #8 and #17–20. It does not flag #2, because when #2 happened only Thao had used the device

Neither rule catches it:
- Rule A compares IP country with GPS country; it does not look at devices. 
- Rule B needs an amount above 3× the customer's average, which #8 (2,000,000 VND) and #17–19 (10,000–20,000 VND) do not meet. Its "new device" condition asks whether the device is new to this customer, not whether another customer has used it

It wrongly flags an innocent customer when:
- family members share a device
- a device is used by many people: internet cafe, shop tablets, company devices
- device IDs are not unique

A fraud ring would adapt by using a different device, or a different device ID, for each victim. Then each device has only one customer and the signal flags nothing.