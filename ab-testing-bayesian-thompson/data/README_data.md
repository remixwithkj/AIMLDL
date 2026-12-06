# jphone_p4_preorders.csv — data dictionary

Simulated to mirror a real launch test (illustrative data for the Bayesian A/B notebook).
8,000 rows, one per visitor, in arrival order. Seed 2026.

| Column | Meaning |
|---|---|
| visitor_id | V00001 … V08000, in arrival order |
| week | 1–4 (each week: 1,000 visitors per communication) |
| day | 1–28 |
| communication | Camera or Battery (random split, exactly 1,000 each per week) |
| pre_ordered | 1 = pre-ordered, 0 = did not |

Cumulative pre-orders (matches the blog and the "Bayesian A-B test" spreadsheet tab):

| After week | Visitors per version | Camera | Battery |
|---|---|---|---|
| 1 | 1,000 | 98 | 115 |
| 2 | 2,000 | 200 | 240 |
| 3 | 3,000 | 297 | 358 |
| 4 | 4,000 | 400 | 480 |
