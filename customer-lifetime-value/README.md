# What is a customer really worth? From RFM segments to CLV

**Which segments to go after, and how much to spend on each.** Companion notebook and spreadsheet for the aimldl.io post.

**Blog:** [What is a customer really worth? From RFM segments to CLV](https://aimldl.io/2026/12/28/customer-lifetime-value-rfm-segments/)  
**Kaggle notebook:** [What is a customer really worth? RFM to CLV](https://www.kaggle.com/code/krjynt/what-is-a-customer-really-worth-rfm-to-clv)  
**Also on:** [Kaggle writeup](https://www.kaggle.com/writeups/krjynt/what-is-a-customer-really-worth-from-rfm-segments) · [Medium](https://medium.com/@kumarjay3647/what-is-a-customer-really-worth-from-rfm-segments-to-clv-cb7bc3cec08f)  
**Data:** [Online Retail II, merged 2009–2011](https://www.kaggle.com/datasets/krjynt/online-retail-ii-2009-2011-merged) (public; the notebook downloads it from Kaggle)  
**Builds on:** [All Customers Are Equal, But Some Are More Equal Than Others: RFM, Step by Step](https://aimldl.io/2026/10/24/all-customers-are-equal-but-some-are-more-equal-than-others-rfm-step-by-step/) ([code](../rfm-analysis))

---

## What this does

RFM puts customers into 11 named segments. This takes the next step: it puts a customer lifetime value (CLV) on each segment, and a limit on what to spend to keep it.

1. **The CLV formula:** `CLV = m(1 + i) ÷ (1 + i − r)`, checked against a year-by-year sum.
2. **CLV against retention:** a hyperbola, so the last few points of retention are worth the most.
3. **From segment to spend, in nine steps:** customers today, average yearly spend, customers a year earlier, how many bought again, retention, CLV per customer, CLV of the segment, break-even spend per customer, break-even spend for the segment.
4. **Cautions:** what if the gain doesn't last, new customers, small segments.
5. **Any buying cycle:** `CLV = m(1 + i)^T ÷ ((1 + i)^T − r)`, for windows shorter or longer than a year.

| Symbol | Meaning |
|---|---|
| m | Margin expected from a customer in one window (a year, unless T says otherwise) |
| r | Retention rate: the chance that the customer buys again in the next window |
| i | Yearly discount rate: the return given up by not putting the money into the next best option of similar risk |
| T | Length of the window in years: 0.5 for six months, 1 for a year, 3 for three years |

## What it finds (example data)

| Segment | Customers today | Retention | CLV per customer | Break-even spend per customer | Break-even spend for the segment |
|---|---|---|---|---|---|
| Champions | 1,046 | 91% | £5,380 | £1,859 | £1,944,700 |
| Loyal | 102 | 78% | £1,887 | £347 | £35,400 |
| Can't lose them | 70 | 63% | £1,180 | £140 | £9,800 |
| Potential loyalists | 613 | 69% | £577 | £80 | £49,200 |
| Needs attention | 149 | 70% | £638 | £92 | £13,700 |
| At risk | 145 | 61% | £509 | £58 | £8,400 |
| Hibernating | 322 | 39% | £190 | £14 | £4,600 |
| About to sleep | 169 | 42% | £165 | £13 | £2,200 |
| Promising | 196 | 48% | £158 | £14 | £2,700 |
| New customers | 189 | 49% | £145 | £13 | £2,500 |
| Lost | 605 | 32% | £131 | £9 | £5,400 |

Break-even spend is the rise in CLV if a campaign lifts retention by 5 points and the gain lasts. It is a ceiling, not a target.

![From segment to spend, in nine steps](charts/segment_to_spend_steps.png)
![How much to spend on each segment](charts/segment_spend_limits.png)
![CLV against retention](charts/clv_vs_retention.png)
![CLV for any buying cycle](charts/clv_any_cycle.png)

## Files

| File | What it is |
|---|---|
| `CLV_from_RFM_segments.ipynb` | The notebook: formula, retention curve, RFM segments, nine steps, cautions, any buying cycle |
| `CLV_calculator.xlsx` | The spreadsheet, no code needed. **Segments:** all 11 segments, how each column is worked out, and one segment step by step. **Calculator:** compare two customers of your own. **Notes:** source, rules and limits |
| `charts/` | Graphics used in the blog, in wide and phone versions |

## Use it on your own data

**Spreadsheet:** change the yellow cells only. In *Calculator*, enter the window, margin, retention, discount rate, expected retention gain and campaign cost, and read off the break-even spend. In *Segments*, replace the example rows with your own.

**Notebook:**
1. Set `DATA_PATH` to your own CSV of transactions with the same columns (Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country). You need two years of data.
2. Set `MARGIN`, `DISCOUNT_RATE` and `RETENTION_GAIN`.
3. Change the dates in the segment and retention cells to your own two windows, and adjust the RFM bands to your business.
4. Run all cells.

**Assumptions to keep in mind:** 30% margin (the data has none) and a 10% discount rate; spend and retention stay the same every year; today's customers return at the same rate as last year's; wholesalers are left out.
