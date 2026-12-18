# The human mind can't fake randomness

**Benford's law: the first gate before fraud and outlier analysis.** Real-world amounts start with 1 about 30% of the time and with 9 under 5% of the time. Made-up numbers don't follow that pattern. This spreadsheet runs the first-digit test on a set of amounts and scores how far they drift. Companion workbook for the aimldl.io fun fact.

**Data:** illustrative. The 500 voucher amounts are made up to demonstrate the method; they are not from any real company. Replace them with your own and the workbook recalculates.

---

## What's in the workbook

| Sheet | What it does |
|---|---|
| **Read me** | How to use it, colour legend, sources |
| **Benford test** | Columns (A) to (G) with their formulas, mean absolute deviation (MAD), verdict, the digit to look at, and vouchers bunched just under the approval limit; expected-vs-actual chart |
| **Vouchers** | 500 sample amounts (blue = input) and their first digits |
| **Rubric** | MAD cut-offs, deeper checks to run next, and when the test does not apply |

## The method

| Column | Meaning | Formula |
|---|---|---|
| (A) | First digit | `=INT(Amount/10^INT(LOG10(Amount)))` |
| (B) | Expected share | `=LOG10(1+1/A)` |
| (C) | Expected count | `=N*B` |
| (D) | Actual count | `=COUNTIF(first digits, A)` |
| (E) | Actual share | `=D/N` |
| (F) | Difference | `=E-B` (+ too many, − too few) |
| (G) | Absolute deviation | `=ABS(F)` |
| MAD | Mean absolute deviation | `=AVERAGE(G)` |

![Expected share by first digit](charts/benford_distribution_desktop.png)
![Worked first-digit test on 500 illustrative vouchers](charts/voucher_test_desktop.png)

## Reading the result (first digit)

| MAD | Verdict |
|---|---|
| Up to 0.6% | Close fit |
| 0.6% to 1.2% | Acceptable |
| 1.2% to 1.5% | Borderline |
| Above 1.5% | Doesn't fit: look deeper |

In the sample, MAD is 3.34% and digit 4 is 24.0% against 9.7% expected, pointing to vouchers of ₹40,000–49,999, just under a ₹50,000 approval limit. A mismatch shows where to look; it does not prove fraud.

**Does not apply to:** capped amounts, assigned numbers (invoice IDs, PIN codes), set prices (99, 499), tightly clustered values (heights, exam scores) and small samples.

## References

- Newcomb, S. (1881). Note on the Frequency of Use of the Different Digits in Natural Numbers. *American Journal of Mathematics*, 4(1), 39–40. https://doi.org/10.2307/2369148
- Benford, F. (1938). The Law of Anomalous Numbers. *Proceedings of the American Philosophical Society*, 78(4), 551–572.
- Nigrini, M. J. (1999). I've Got Your Number. *Journal of Accountancy*, 187(5), 79–83. https://www.journalofaccountancy.com/issues/1999/may/nigrini.html
- Nigrini, M. J. (2012). *Benford's Law: Applications for Forensic Accounting, Auditing, and Fraud Detection*. Wiley.
- Singh, S. S. (2016). Using Benford's Law in Audit. CAG of India (RTI Kolkata). https://saiindia.gov.in/uploads/research_paper/RES-2-Benford-05ebe241db89494-32544853.pdf

---
Kumar Jayant · [aimldl.io](https://aimldl.io)
