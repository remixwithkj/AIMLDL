# A/B testing: the most used, partly understood, often misused tool

**The many colours of A/B: go/no-go decisions with A/B, A/B/n and multivariate tests.** Companion spreadsheet for the aimldl.io post.

**Blog:** [A/B testing: the most used, partly understood, often misused tool](https://aimldl.io/2026/12/01/ab-testing-ab-abn-multivariate/)  
**Part 2 (Bayesian A/B and Thompson sampling):** [blog](https://aimldl.io/2026/12/07/bayesian-ab-testing-thompson-sampling/) · [code](https://github.com/remixwithkj/AIMLDL/tree/main/ab-testing-bayesian-thompson)  
**Previous post:** [Customer segments are not isolated islands; they are a continuum of probabilities](https://aimldl.io/2026/11/22/customer-segments-are-a-continuum-of-probabilities/) · [code](https://github.com/remixwithkj/AIMLDL/tree/main/github_upload/customer-affinity-segmentation)

---

## What this does

jPhone P4, the phone shortlisted in the previous post, is about to launch. Advance booking opens with a two-week pre-order window, and the marketing team has to decide which message brings in more pre-orders. The team tests it three ways, one for each type of test:

![jPhone P4: one question, three tests](charts/p4_tests.png)

The spreadsheet works through each test step by step, with live formulas. Change the blue input cells and every result, decision and conclusion updates.

![The A/B testing continuum](charts/ab_continuum.png)

## The four tabs

| Tab | Test | Steps in the sheet |
|---|---|---|
| `A-B test` | Two leaflets with coded coupons, 20 stores (manual A/B) | Hypotheses (two-sided and right-tail) → 95% confidence interval → pooled z-test → final conclusion |
| `A-B-n test` | Four headlines on the pre-order page | Chi-square gate → raised bar (Bonferroni) → each headline vs the control → right-tail check for the winner → final conclusion |
| `Multivariate test` | 4 headlines × 6 hero images = 24 versions | Chi-square gate → main effects (headline, image) → interaction check → winners vs the control at a raised bar → final conclusion |
| `Bayesian A-B test` | Camera vs Battery headline, checked weekly (Part 2) | Prior → updated beliefs and 95% ranges → 10,000 draws: chance Battery is better → expected loss → stop rule → final conclusion |

## What it finds (illustrative data)

- **A/B:** the battery leaflet redeems at 3.6% vs 3.0% for the camera leaflet. Both tests reject "no difference": B is better.
- **A/B/n:** only the Battery headline beats the Camera control (12.0% vs 10.0%). Price looks like a 10% lift but could be luck.
- **Multivariate:** the headline matters on its own, the image does not. Together they surprise: the Creators headline, ordinary on its own, jumps to 13.2% with the "Creator at work" image, the best of all 24 versions.

![Steps for an A/B test](charts/ab_steps.png)
![Steps for an A/B/n test](charts/abn_steps.png)
![Steps for a multivariate test](charts/mv_steps.png)

## Files

| File | What it is |
|---|---|
| `Variants of AB testing.xlsx` | The workbook: A-B test, A-B-n test, Multivariate test and Bayesian A-B test tabs |
| `charts/` | Graphics used in the blog (wide versions; `_mobile` versions for small screens) |

## Use it on your own test

- Open the workbook in Excel, Google Sheets or LibreOffice.
- Replace the blue cells with your own counts (visitors or leaflets, and conversions) and, if you like, the significance level.
- Read each tab's **Final conclusion**.
- Decide the hypotheses, the significance level, the sample size and the duration **before** the test, and run all versions at the same time.

Formulas follow Jaggia & Kelly, *Business Statistics: Communicating with Numbers*, 4th ed., McGraw Hill, 2022 (confidence interval and test statistic for p1 − p2), with a chi-square test of independence and a Bonferroni correction for A/B/n and multivariate tests.

> The data is fully simulated. It illustrates the method; it is not evidence about the phone market.

---

Kumar Jayant · [aimldl.io](https://aimldl.io)
