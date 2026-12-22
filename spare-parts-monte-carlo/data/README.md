# Spare parts Monte Carlo: synthetic dataset

Synthetic data for the blog on sizing spare-part stock with Monte Carlo simulation.
All figures are made up. Re-create them exactly with `python generate_dataset.py` (seed 2026).

## Files

| File | Rows | One row per |
|---|---|---|
| `sku_master.csv` | 30 | Product SKU |
| `spare_parts.csv` | 20 | Spare part |
| `sku_spare_map.csv` | 46 | SKU–spare link |
| `monthly_sales.csv` | 360 | SKU × month (Dec 2025 – Nov 2026) |

## Columns

**sku_master.csv**
- `sku_id`: FAU-01..10, SHW-01..10, TNK-<variant>, MIR-01..04
- `category`: Faucet, Showerhead, In-wall tank, Electronic mirror
- `range_name`: descriptive name
- `ufr_12m`: unit failure rate, the share of units that fail within 12 months of sale (0.01–0.05)

**spare_parts.csv**
- `spare_id`, `spare_name`, `category`
- `part_type`: `unique` (one SKU only) or `common` (shared by every SKU in the category)

**sku_spare_map.csv**
- `sku_id`, `spare_id`, `part_type`
- Faucets and in-wall tanks have one unique and one common part; showerheads and mirrors have only a common part.

**monthly_sales.csv**
- `sku_id`, `month` (YYYY-MM), `units_sold` (5,000–9,000)
- Each SKU has its own typical sales level with month-to-month noise, kept inside 5,000–9,000.

## Spare parts at a glance

| Category | Unique part (per SKU) | Common part (shared) |
|---|---|---|
| Faucet (10) | Handle ×10 | Aerator |
| Showerhead (10) | — | Flow regulator |
| In-wall tank (6) | Tank body ×6 | Siphonic control |
| Electronic mirror (4) | — | Driver |

## Assumptions left to the model (not in the data)
- Failure split: 60% common part, 40% unique part. SKUs with no unique part send 100% to the common part, unless the model says otherwise.
- Exposure: installed base = trailing 12 months of sales; monthly failure probability = `ufr_12m / 12`.
- Service level for stocking, e.g. 95%.
