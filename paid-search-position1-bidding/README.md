# Pole position in paid search: winning the top slot, losing the profit

**Bidding and winning for position 1 on SERP might not yield the best ROI. Impressions and clicks look great at the top; however CLV and conversion rate should objectively decide whether the slot is worth it.** Companion notebook for the aimldl.io post.

**Blog:** [Pole position in paid search: winning the top slot, losing the profit](https://aimldl.io/2026/12/13/pole-position-paid-search-bidding/)  
**Kaggle notebook:** [Pole position in paid search: top slot vs profit](https://www.kaggle.com/code/krjynt/pole-position-in-paid-search-top-slot-vs-profit)  
**Data:** none. Every input is an illustrative estimate set in the notebook's Settings cell; replace them with your own and run all cells again.

---

## What this does

Works through the numbers behind the post:

1. **The auction:** how Google ranks ads by Ad Rank (bid × quality × ad assets) and what each ad actually pays per click.
2. **The profit model:** clicks rise with the bid and flatten, so profit = clicks × (V − cost per click) peaks at a best bid **b\*** well below the breakeven value V = CLV × conversion rate. The notebook solves for b\* numerically.
3. **Seven Indian categories and three archetypes:** best bid, clicks and maximum monthly profit for each.
4. **How far below breakeven to bid:** b\*/V depends only on β × V.
5. **What overbidding costs:** profit at 1.5× and 2× the best bid.
6. **From b\* to Target ROAS:** Target ROAS = V ÷ b\* for each cluster.

![The highest bid does not win the top slot](charts/ad_rank_flip.png)
![Formulation flow for the profit model](charts/profit_model_steps.png)

## What it finds (illustrative estimates)

- In the seven moderate-value Indian categories, the best bid is **24%–31% of V** and already captures **75%–86%** of the clicks the keyword can deliver.
- Where CLV, conversion rate or both are high, the best bid is higher in rupees (₹146–₹579) but an even smaller share of V (12%–23%), leaving room to pay for position 1.
- Doubling the bid above b\* cuts profit by roughly 12%–32%.

![Parameter estimates and profit-maximising bids](charts/india_bid_solutions.png)
![Highest bid is not highest profit](charts/india_bid_curves.png)
![Three archetypes](charts/archetypes_table.png)
![When Position 1 can pay](charts/archetype_bid_curves.png)
![Position 1: when it fails, when it pays](charts/position1_fail_pay.png)
![General bidding framework](charts/bidding_framework.png)
![Feed Google the right value](charts/playbook_troas.png)

## Files

| File | What it is |
|---|---|
| `Top_position_bidding.ipynb` | The notebook: settings, auction, profit model and b\* solver, Indian categories, archetypes, b\*/V vs β × V, overbidding cost, Target ROAS, CLV check |
| `charts/` | Graphics used in the blog |

## Use it on your own keywords

In the Settings cell, enter for each keyword cluster: net CLV (₹), click-to-sale conversion rate, maximum monthly clicks (α, from Google Keyword Planner) and bid sensitivity (β, from the Google Ads bid simulator). Run all cells to get the best bid, the profit at that bid and the Target ROAS to set. Compare the best bid with Keyword Planner's "top of page bid (high range)" to see whether position 1 is worth paying for.
