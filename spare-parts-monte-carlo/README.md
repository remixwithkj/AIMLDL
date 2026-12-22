# For want of a washer, the trust was lost

**Stock spare parts with Monte Carlo simulation for a service level, not for unreliable monthly averages.** Companion notebook for the aimldl.io post.

**Blog:** [For want of a washer, the trust was lost](https://aimldl.io/2026/12/22/for-want-of-a-washer-spare-parts-monte-carlo/)  
**Kaggle notebook:** [For want of a washer, the trust was lost](https://www.kaggle.com/code/krjynt/for-want-of-a-washer-the-trust-was-lost)  
**Kaggle dataset:** [For want of a washer, the trust was lost](https://www.kaggle.com/datasets/krjynt/spare-parts-demand-monte-carlo)  
**Data:** synthetic, in [`data/`](data/) (same files as the Kaggle dataset). All figures are made up and only illustrate the method.

---

## What this does

A service team keeps spares for 30 bathroom products (10 faucets, 10 showerheads, 6 in-wall tanks, 4 electronic mirrors) using 20 spare parts, 16 unique and 4 common. The notebook works out how many units of each spare to stock next month:

1. **Installed base and failure rates:** units sold in the last 12 months, and each SKU's monthly failure chance (UFR ÷ 12).
2. **One month, step by step:** one binomial draw per SKU against the usual arithmetic plan (installed base × failure rate).
3. **10,000 months:** the same draw repeated 10,000 times, giving the full spread of demand for every spare.
4. **Stock for 90%, 95% and 99% of months:** the percentile of simulated demand for each spare, against the arithmetic plan.
5. **Risk pooling:** why common parts need a far smaller buffer than unique parts.
6. **Choosing the service level:** parts stocked vs customers left waiting.

## What it finds (synthetic data)

- The arithmetic plan is right about the average but covers demand in only about **half the months** for each spare, and never has all 20 spares in stock together.
- **95% cover needs only ~7% more stock** (6,776 vs 6,318 parts) and cuts customers waiting for a part from ~108 to 6 a month.
- **Common parts need 3–7% extra** for 95% cover; **unique parts need 14–28%**. The extra stock follows roughly 1.65 ÷ √(average monthly demand).
- **Each step up costs more and buys less:** the plan → 90% saves 94 waiting customers for 352 parts; 95% → 99% saves 5 for 203 parts.

![One simulated month vs the arithmetic plan](charts/step4_one_month_faucets.png)
![10,000 simulated months: how far faucet spares swing](charts/step5_10000_months_faucets.png)
![Top 5 spares by demand](charts/step5_top5_spares.png)
![Stock for each service level: faucet spares](charts/step6_service_levels_faucets.png)
![Stock for each service level: all 20 spares](charts/step6_service_levels_all.png)
![Why common parts need less: risk pooling](charts/step7_risk_pooling.png)
![Choosing the service level](charts/step8_service_level_tradeoff.png)

## Files

| File | What it is |
|---|---|
| `For_want_of_a_washer_the_trust_was_lost.ipynb` | The notebook: setup, data load (Kaggle or your own files), installed base, one month, 10,000 months, stock per service level, risk pooling, choosing the service level, conclusions |
| `data/` | The synthetic dataset (4 CSV files), its README and `generate_dataset.py` (seed 2026) |
| `charts/` | Graphics used in the blog, each in a wide and a mobile version |

## Use it on your own data

1. In Step 2, comment out the Kaggle download and use Option B to upload your four CSV files with the same columns: SKU list with UFRs, spares list, SKU-to-spare map, and 12 months of unit sales.
2. In the settings, set the common/unique failure split, the service levels and the number of simulated months.
3. Run all cells.

**Assumptions to keep in mind:** units fail independently at the same rate (a defective batch or ageing products make demand swing harder); installed base = last 12 months of sales and failure rates hold for next month; stock is replenished monthly and arrives instantly; one product = one customer.
