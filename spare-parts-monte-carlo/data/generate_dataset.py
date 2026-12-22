"""
Synthetic dataset for the blog:
"How many spare parts should a service team stock? A Monte Carlo answer."

Creates four CSV files in the same folder as this script:
  sku_master.csv      30 SKUs with category, range and 12-month failure rate (UFR)
  spare_parts.csv     20 spare parts, unique or common
  sku_spare_map.csv   which spare parts each SKU uses
  monthly_sales.csv   trailing 12 months of unit sales per SKU (Dec 2025 - Nov 2026)

All figures are synthetic. Re-running with the same SEED gives identical files.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2026
rng = np.random.default_rng(SEED)
OUT = Path(__file__).parent

UFR_MIN, UFR_MAX = 0.01, 0.05          # 12-month unit failure rate range
SALES_MIN, SALES_MAX = 5_000, 9_000    # monthly unit sales range
MONTHS = pd.period_range("2025-12", "2026-11", freq="M").astype(str)

# ---------------------------------------------------------------- spare parts
spares = []
for i in range(1, 11):
    spares.append((f"SP-HDL-{i:02d}", f"Faucet handle, range {i:02d}", "Faucet", "unique"))
spares.append(("SP-AER", "Aerator", "Faucet", "common"))
spares.append(("SP-FLR", "Flow regulator", "Showerhead", "common"))
tank_variants = [
    ("FRM-MEC", "Frameless, mechanical"),
    ("FRM-PNE", "Frameless, pneumatic"),
    ("HLF-MEC", "Half frame, mechanical"),
    ("HLF-PNE", "Half frame, pneumatic"),
    ("FUL-MEC", "Full frame, mechanical"),
    ("FUL-PNE", "Full frame, pneumatic"),
]
for code, name in tank_variants:
    spares.append((f"SP-TNK-{code}", f"In-wall tank body, {name.lower()}", "In-wall tank", "unique"))
spares.append(("SP-SIP", "Siphonic control", "In-wall tank", "common"))
spares.append(("SP-DRV", "Mirror driver", "Electronic mirror", "common"))
spare_parts = pd.DataFrame(spares, columns=["spare_id", "spare_name", "category", "part_type"])

# ---------------------------------------------------------------- SKUs + map
skus, links = [], []
for i in range(1, 11):
    sku = f"FAU-{i:02d}"
    skus.append((sku, "Faucet", f"Faucet range {i:02d}"))
    links += [(sku, f"SP-HDL-{i:02d}", "unique"), (sku, "SP-AER", "common")]
for i in range(1, 11):
    sku = f"SHW-{i:02d}"
    skus.append((sku, "Showerhead", f"Showerhead range {i:02d}"))
    links.append((sku, "SP-FLR", "common"))
for code, name in tank_variants:
    sku = f"TNK-{code}"
    skus.append((sku, "In-wall tank", f"In-wall tank, {name.lower()}"))
    links += [(sku, f"SP-TNK-{code}", "unique"), (sku, "SP-SIP", "common")]
for i in range(1, 5):
    sku = f"MIR-{i:02d}"
    skus.append((sku, "Electronic mirror", f"Electronic mirror range {i:02d}"))
    links.append((sku, "SP-DRV", "common"))

sku_master = pd.DataFrame(skus, columns=["sku_id", "category", "range_name"])
sku_master["ufr_12m"] = rng.uniform(UFR_MIN, UFR_MAX, len(sku_master)).round(4)
sku_spare_map = pd.DataFrame(links, columns=["sku_id", "spare_id", "part_type"])

# ---------------------------------------------------------------- monthly sales
# Each SKU gets its own typical level, then month-to-month noise,
# kept inside the 5,000-9,000 range.
base = rng.uniform(5_800, 8_200, len(sku_master))
noise = rng.normal(0, 600, (len(sku_master), len(MONTHS)))
units = np.clip(base[:, None] + noise, SALES_MIN, SALES_MAX).round().astype(int)
monthly_sales = (
    pd.DataFrame(units, index=sku_master["sku_id"], columns=MONTHS)
    .rename_axis(index="sku_id", columns="month")
    .stack()
    .rename("units_sold")
    .reset_index()
)

# ---------------------------------------------------------------- save
spare_parts.to_csv(OUT / "spare_parts.csv", index=False)
sku_master.to_csv(OUT / "sku_master.csv", index=False)
sku_spare_map.to_csv(OUT / "sku_spare_map.csv", index=False)
monthly_sales.to_csv(OUT / "monthly_sales.csv", index=False)

print(f"SKUs: {len(sku_master)} | spares: {len(spare_parts)} | "
      f"map rows: {len(sku_spare_map)} | sales rows: {len(monthly_sales)}")
