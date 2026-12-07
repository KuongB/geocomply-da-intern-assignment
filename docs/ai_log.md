# AI usage log

Raw notes for the AI-usage paragraph in the write-up. Add a row whenever AI produced something you kept, changed or rejected.

| date | phase | what AI did | kept / changed / rejected — and why |
|---|---|---|---|
| 2026-12-07 | 0 | Used Claude Code to turn the two tables in the assignment (Customers, Transactions) into `data/customers.csv` and `data/transactions.csv`. It re-joined cells that were broken across lines, stored amounts as plain integers, kept times in GMT+7, and left the data errors as they were (latitude −92 in #7, IP 156.33.341.9 in #9). | **Kept, after checking.** The markdown copy had #5's device ID split, with part of it sitting in a table header, so at first this was only an assumption. Checking against the original PDF showed row #5 is split across a page break, and all 189 transaction cells and the 3 customer rows match. Errors were kept on purpose so the Part 1 script can flag them. |
| 2026-12-07 | 1 | Used Claude Code to format two drafts I wrote myself: the data checks (`docs/part1_data_checks.md`) and my verdicts for the 21 transactions (`docs/part1_verdicts.md`). It turned my notes into clear tables and sections and tidied the wording. | **Kept the format; the content is mine.** The verdicts, confidence levels, reasons and the list of data errors come from my drafts. I asked for the verdict reasons to stay as what I can read straight from the data (usual device, home location, repeated devices/IPs, amounts), with no computed speeds or IP lookups. Those checks are left to the Part 1 script. |
