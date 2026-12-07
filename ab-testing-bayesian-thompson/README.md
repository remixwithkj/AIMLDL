# A step change upgrade to A/B: test smarter, stop sooner, stay assured

**Which ad wins, what's the cost of a wrong call – let your visitors decide the odds.** Companion notebook for the aimldl.io post (A/B testing, Part 2).

**Blog:** [A step change upgrade from A/B: test smarter, stop sooner, stay assured](https://aimldl.io/2026/12/07/bayesian-ab-testing-thompson-sampling/)  
**Kaggle notebook:** [A step change upgrade to A/B testing](https://www.kaggle.com/code/krjynt/a-step-change-upgrade-to-a-b-testing)  
**Dataset:** [jPhone P4 pre-orders: Camera vs Battery A/B test](https://www.kaggle.com/datasets/krjynt/jphone-p4-pre-orders-camera-vs-battery-ab-test) (CC BY 4.0)  
**Previous post:** [A/B testing: the most used, partly understood, often misused tool](https://aimldl.io/2026/12/01/ab-testing-ab-abn-multivariate/) · [code](https://github.com/remixwithkj/AIMLDL/tree/main/ab-testing-variants)

---

## What this does

The same jPhone P4 launch test from Part 1, Camera vs Battery, run two ways on one dataset of 8,000 visitors:

- **Part A: Bayesian A/B** (even split, then decide). Keeps a belief (a Beta curve) about each communication's true pre-order rate, updates it every week, and stops once the **expected loss** of backing the leader is small enough.
- **Part B: a bandit using Thompson sampling** (shift traffic as you learn). Uses the same beliefs to choose which communication each visitor sees, so more visitors go to the likely winner while the test runs. Run as a *replay* on the recorded visitors, which is fair because the original split was random.

> While traditional A/B hands you a verdict, Bayesian A/B works on probabilities that keep getting updated with every new set of visitors, so managers can make an informed choice based on the price of being wrong.

![Beliefs sharpen and pull apart as visitors come in](charts/01_belief_curves.png)

## What it finds (illustrative data)

| | Bayesian A/B | Thompson bandit |
|---|---|---|
| Decision reached at | Week 2 (2,000 visitors per communication) | Week 4 |
| Chance Battery is the better communication | 97.6% | 98.5% |
| Pre-orders at risk per week at the decision (40,000 visitors a week) | about 3 | about 4 |
| Pre-orders given up during the 4-week window | about 40 | about 14 |
| What you learn about Camera | A lot (2,000 visitors) | Little (348 visitors) |

- **Battery wins:** about 12% pre-orders vs 10% for Camera, a lift of about 20%.
- **Bayesian A/B decides sooner;** Part 1's traditional test needed 3,838 visitors per communication.
- **The bandit earns more while it learns,** but takes longer to be sure, because Camera gets too few visitors to pin down its rate.

![Expected loss: what a wrong call would cost, week by week](charts/03_expected_loss.png)
![Traffic drifts to Battery as evidence builds](charts/04_bandit_traffic_shift.png)
![The bandit takes longer to be sure](charts/05_bandit_vs_ab_expected_loss.png)

**More than two communications:** the same approach can be had for N number of communications (where N > 2); the only thing that will change is the number of visitors required for the test.

## Who offers what

Which tools offer A/B variants, a Bayesian A/B readout and Thompson sampling, under each vendor's own product names (sources in `charts/SOURCES_tools_graphic.md`; vendor features change, so check before relying on them):

![Who offers what: A/B variants, Bayesian A/B and Thompson sampling](charts/ab_tools_landscape.png)

## Files

| File | What it is |
|---|---|
| `Step_change_upgrade_to_AB_testing.ipynb` | The notebook: settings, input check, Part A (steps 3–5), Part B (steps 6–8), side by side and recommendations, with intermediate tables at each step |
| `data/jphone_p4_preorders.csv` | 8,000 visitors, one row each, in arrival order: `visitor_id`, `week`, `day`, `communication`, `pre_ordered` |
| `data/README_data.md` | Data dictionary and weekly pre-order counts |
| `charts/` | Notebook charts, and the tools graphic used in the blog (wide and `_mobile` versions) |

The Part 1 workbook in [`ab-testing-variants`](https://github.com/remixwithkj/AIMLDL/tree/main/ab-testing-variants) now has a fourth tab, **Bayesian A-B test**, that works through Part A with live formulas.

## Use it on your own test

- Open the notebook on Kaggle, in Colab or locally (Python with numpy, pandas, scipy, matplotlib). The Settings cell finds the data on Kaggle, next to the notebook, or downloads it with `kagglehub`.
- Your data needs one row per visitor, a column naming the communication they saw and a 1/0 column for the response. For the bandit replay, the visitors must have been split at random.
- Change only the **Settings** cell: file, column names, the two communications, the starting belief (prior), the loss you can live with, the minimum run and the random seed. Then run all.
- Agree the stop rule **before** the test starts, and run at least one full business cycle.

> The data is fully simulated. It illustrates the method; it is not evidence about the phone market.

---

Kumar Jayant · [aimldl.io](https://aimldl.io)
