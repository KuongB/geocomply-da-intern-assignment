# **Intern Case Study — Account Takeover at GeoTech** 

## **Overview** 

This case study tests how you reason about fraud and how you turn that reasoning into working code. The data fits on one page, but it contains traps that only careful thinking will catch. 

**Scenario.** In September 2020, Thao found many transactions on her bank statement that she did not make. She asked GeoTech Firm for help. GeoTech pulled the activity of two other customers that its system flagged the same month. Your job is to work out what really happened, how to detect it, and how an AI assistant could help analysts do this faster. 

**Time.** 3–4 hours in total, submitted within 3 days: about 90 minutes for Part 1, 45 for Part 2 and 60 for Part 3. Python is required for Parts 1 and 2, and one question needs SQL. Part 3 is design only. Copy the two tables below into CSV files to start. If you run short of time, submit what you have and tell us what you would do next: we value clear reasoning over complete coverage. 

**AI tools.** You may use AI assistants. Tell us where you used them and where you disagreed with them. We care most about your own judgment. 

**What we look for:** you question the data before trusting it, separate strong evidence from weak evidence, say “I can’t tell” when that is the honest answer, back your conclusions with simple, tested code, and explain your reasoning so an analyst can act on it. 

All names and data are fictional and used for recruiting only. 

## **The case** 

**Customers** 

|**Customer**|**Home**|**Usual device**|**What we know**|
|---|---|---|---|
|Thao|Ho Chi Minh City|F4:5C:89:A3:03:A7|Reported “a huge<br>amount” of unknown<br>transactions in<br>September; did not say<br>which ones|
|Minh|Ho Chi Minh City|3C:22:FB:10:4A:91|Travels abroad for work<br>and uses a company<br>VPN. The bank’s rule<br>flagged him and froze<br>his card on Sep 12. He<br>has not complained of<br>fraud|
|Lan|Hanoi|D8:BB:2C:71:0E:5A|Disputed one<br>transaction (#20) only|



**Transactions.** All times are recorded in Vietnam time (GMT+7), wherever the transaction happened. 

|**#**|**Customer**|**Time**<br>**(GMT+7)**|**Amount**<br>**(VND)**|**Vendor**|**Latitude**|**Longitude**|**IP address**|**Device ID**|
|---|---|---|---|---|---|---|---|---|
|1|Thao|2020-09-0<br>2 18:43|1,000,000|Tiki|10.772109<br>5|106.69827<br>84|118.69.35.<br>205|F4:5C:89:A<br>3:03:A7|
|2|Thao|2020-09-0<br>5 20:40|2,000,000|Apple|20.837134|106.68636<br>5|156.33.24<br>1.5|A8:20:66:5<br>8:8D:41|
|3|Thao|2020-09-0<br>6 05:26|3,000,000|Microsoft|38.897710|-77.03648<br>7|13.32.32.0|BC:3D:85:<br>22:19:BC|
|4|Thao|2020-09-1<br>0 08:06|3,000,000|Nike|48.794301|29.116393|173.166.1<br>64.121|D0:77:14:9<br>C:77:24|
|5|Thao|2020-09-1<br>5 22:40|3,000,000|Amazon|38.897575|-77.03564<br>1|156.33.24<br>1.8|BE084451-<br>3CC0-46FB|



|**#**|**Customer**|**Time**<br>**(GMT+7)**|**Amount**<br>**(VND)**|**Vendor**|**Latitude**|**Longitude**|**IP address**|**Device ID**<br>-8CCE-<br>F29D2C48<br>B68D|
|---|---|---|---|---|---|---|---|---|
|6|Thao|2020-09-1<br>6 21:15|3,200,000|Adidas|-30.41850<br>6|-131.5699<br>66|173.166.1<br>75.121|00:9D:6B:0<br>D:03:0C|
|7|Thao|2020-09-1<br>8 23:40|3,500,000|Chanel|-92.25342<br>5|-12.56842<br>20|98.139.21<br>2.180|86310E68-<br>9C9A-437E<br>-9EA7-58C<br>CD3DEB16<br>8|
|8|Thao|2020-09-1<br>9 20:42|2,000,000|Lazada|38.897197|-77.03751<br>1|156.33.24<br>2.9|A8:20:66:5<br>8:8D:41|
|9|Thao|2020-09-2<br>0 09:58|5,000,000|Puma|10.772836|106.69795<br>2|156.33.34<br>1.9|E892B60A-<br>05EB-4F56<br>-9C1D-<br>AE6C08FF<br>1E55|
|10|Thao|2020-09-2<br>5 03:56|2,500,000|Google|-37.80967<br>7|144.96755<br>7|156.33.24<br>1.10|BC:3D:85:<br>22:19:BC|
|11|Minh|2020-09-0<br>3 09:10|350,000|Grab|10.776900|106.70090<br>0|113.161.1<br>2.40|3C:22:FB:1<br>0:4A:91|
|12|Minh|2020-09-0<br>3 21:05|1,800,000|Changi<br>Duty Free|1.364400|103.99150<br>0|103.252.2<br>00.14|3C:22:FB:1<br>0:4A:91|
|13|Minh|2020-09-0<br>4 07:30|4,500,000|Agoda|35.676200|139.65030<br>0|103.252.2<br>00.14|3C:22:FB:1<br>0:4A:91|
|14|Minh|2020-09-0<br>9 22:15|600,000|Shopee|10.776900|106.70090<br>0|113.161.1<br>2.40|3C:22:FB:1<br>0:4A:91|
|15|Minh|2020-09-1<br>2 23:50|260,000|Netflix|10.776900|106.70090<br>0|173.166.1<br>64.121|3C:22:FB:1<br>0:4A:91|
|16|Lan|2020-09-0<br>7 12:20|85,000|Circle K|21.028500|105.85420<br>0|14.162.5.7<br>7|D8:BB:2C:<br>71:0E:5A|
|17|Lan|2020-09-1<br>9 20:31|10,000|Steam|38.897300|-77.03750<br>0|156.33.24<br>2.11|A8:20:66:5<br>8:8D:41|
|18|Lan|2020-09-1<br>9 20:33|10,000|Steam|38.897300|-77.03750<br>0|156.33.24<br>2.11|A8:20:66:5<br>8:8D:41|
|19|Lan|2020-09-1<br>9 20:36|20,000|Steam|38.897300|-77.03750<br>0|156.33.24<br>2.11|A8:20:66:5<br>8:8D:41|
|20|Lan|2020-09-1<br>9 20:50|4,800,000|Apple|38.897300|-77.03750<br>0|156.33.24<br>2.12|A8:20:66:5<br>8:8D:41|
|21|Lan|2020-09-2<br>0 08:15|55,000|Highlands<br>Coffee|21.028500|105.85420<br>0|14.162.5.7<br>7|D8:BB:2C:<br>71:0E:5A|



## **Part 1 — Read the evidence (35%)** 

1. **Verdicts.** For each transaction, give a verdict (fraud / legit / can’t tell), your confidence, and the evidence you rely on most. Point out which values are data errors rather than fraud signals, and whether they change your verdict. 

2. **Connections.** Are the three cases related? Rank each link you find as strong or weak evidence, and say whether the bank was right to freeze Minh’s card. 

3. **Code it.** Write a short Python script that flags invalid values and computes distance and implied speed from each customer’s previous transaction, plus one SQL query (DuckDB or SQLite) that lists devices used by more than one customer. Use the output to support your answers above. 

## **Part 2 — Think like a detection designer (25%)** 

GeoTech sees 50,000 transactions a day, of which about 200 are confirmed fraud. Its analysts can review 300 transactions a day. Two candidate rules were tested on last month’s data: 

||||**Confirmed fraud**|
|---|---|---|---|
|**Rule**|**Logic**|**Flagged per day**|**among flagged**|
|A|IP country differs from|1,500|150|
||GPS country|||



|**Rule**|**Logic**|**Flagged per day**|**Confirmed fraud**<br>**among flagged**|
|---|---|---|---|
|B|New device + first<br>purchase at this vendor<br>+ amount above 3× the<br>customer’s average|250|90|



1. **Choose a rule.** With 300 reviews a day, would you deploy A, B, both or neither? Back it with precision and recall, say what missing information could change your answer, and explain how relying on customer reports for “confirmed fraud” could mislead you (see Part 1). 

2. **Add a signal.** Propose one new signal from Part 1 that neither rule catches and implement it as a Python function. When would it wrongly flag an innocent customer, and how would a fraud ring adapt to it? 

## **Part 3 — Design the AI investigation agent (40%)** 

GeoTech is testing an AI agent that writes a case summary for each disputed transaction. This is what it wrote for Lan’s dispute (#20): 

**Verdict: FRAUD (confidence 98%).** Transaction #20 was made in Washington, D.C. at 8:50 PM local time, an unusual hour for this customer. Device A8:20:66:58:8D:41 has never been seen on any account before. IP 156.33.242.9 is a known VPN address. The customer has a history of chargebacks. **Recommended action:** block the device and close the customer’s account. 

1. **Review it.** You are the analyst receiving this summary. Go sentence by sentence: what would you accept, what would you reject, and why? Is the verdict right? Is the reasoning right? What important evidence is missing? 

2. **Design the flow.** Draw or describe, step by step, how a better agent should handle a disputed transaction, from receiving the case to returning a result. Show where it calls tools, where it checks its own output, and where it stops and hands the case to a human. A hand-drawn sketch or simple diagram is fine. 

3. **Define the tools.** List up to 5 tools the agent needs. For each, give its name, input, what it returns, and which mistake in the summary above it would have prevented. Explain why the agent should never do distance or time maths itself. 

4. **Design the grounding check.** How would you automatically catch claims the agent made up or got wrong? Walk through what your check would flag in the summary above, and what it could still miss. 

5. **Write the instructions.** Write the instructions (system prompt) you would give the agent, in 300 words or fewer. Include the output format (verdict: fraud / legit / needs_human, confidence, evidence citing a tool, recommended action), what it must never do, and when it must hand the case to a human. 

6. **Trust it.** Name 3 test cases you would use before analysts rely on the agent (at least one where the right answer is “can’t tell”), and the 2 measures you would track. 

**No code, LLM or API key is needed for Part 3, and we will not provide one.** We are assessing how well you understand how an AI agent works: how it uses tools, where it can go wrong, and how to keep it honest. Explain your design in plain words and diagrams. Running an agent will not earn extra points. 

## **Submission and interview** 

- **Submit through Git only.** Push all your work to a public GitHub repository. We do not accept zip files or email attachments. 

- **What the repository must contain:** 

      - a README explaining how to run your code; 

   - code for Parts 1 and 2, with at least one unit test for the data-quality checks; 

   - your write-up (Markdown or PDF, up to 3 pages) with your answers and agent flow diagram; your Part 1 verdict table may go in an appendix; 

   - no API keys or other secrets. 

- **Commit as you work.** We read your commit history to see how your thinking developed. A single final commit is a weaker signal. 

- State your assumptions where the data is unclear. A clearly stated assumption is better than a hidden guess. 

• Add one short paragraph on how you used AI tools, including one place where you disagreed with them. 

Shortlisted candidates join a 60-minute conversation: 15 minutes walking through their answers, 15 minutes in their code, and 30 minutes of discussion. We will add a new transaction or a new fact during the call, ask you to run your code on it, and ask whether your conclusions change. 

