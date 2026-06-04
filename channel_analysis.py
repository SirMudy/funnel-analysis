import pandas as pd
import numpy as np

print("=" * 60)
print("MARKETING CHANNEL ANALYSIS")
print("=" * 60)
print()

# Load data
df = pd.read_csv("funnel_clean.csv")

total_visitors = int(df["is_visitor"].sum())
total_customers = int(df["is_customer"].sum())
total_revenue = df["deal_value"].sum()

# ============================================
# CHANNEL PERFORMANCE OVERVIEW
# ============================================

print("CHANNEL PERFORMANCE OVERVIEW")
print("=" * 60)

channel_perf = df.groupby("channel").agg(
    Visitors    = ("is_visitor",   "sum"),
    Leads       = ("is_lead",      "sum"),
    MQLs        = ("is_mql",       "sum"),
    SQLs        = ("is_sql",       "sum"),
    Customers   = ("is_customer",  "sum"),
    Revenue     = ("deal_value",   "sum"),
    Total_Cost  = ("visit_cost",   "sum"),
    Avg_Quality = ("quality_score","mean")
).round(2)

channel_perf["Conv_Rate"]    = (
    channel_perf["Customers"]
    / channel_perf["Visitors"] * 100
).round(2)

channel_perf["Lead_Rate"]    = (
    channel_perf["Leads"]
    / channel_perf["Visitors"] * 100
).round(2)

channel_perf["Revenue_Pct"]  = (
    channel_perf["Revenue"]
    / total_revenue * 100
).round(1)

channel_perf["Avg_Deal"]     = (
    channel_perf["Revenue"]
    / channel_perf["Customers"].replace(0, 1)
).round(0)

channel_perf["Cost_Per_Lead"] = (
    channel_perf["Total_Cost"]
    / channel_perf["Leads"].replace(0, 1)
).round(2)

channel_perf["Cost_Per_Cust"] = (
    channel_perf["Total_Cost"]
    / channel_perf["Customers"].replace(0, 1)
).round(0)

channel_perf["ROI"] = (
    (channel_perf["Revenue"] - channel_perf["Total_Cost"])
    / channel_perf["Total_Cost"].replace(0, 1)
).round(1)

channel_perf = channel_perf.sort_values(
    "Revenue", ascending=False
)

print(f"  {'Channel':<18} {'Visitors':>9} {'Leads':>7} "
      f"{'Customers':>10} {'Conv%':>7} {'Revenue':>12}")
print("  " + "-" * 68)

for ch, row in channel_perf.iterrows():
    print(f"  {ch:<18} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['Customers']):>10,} "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Revenue']:>11,.0f}")
print()

channel_perf.to_csv("channel_performance.csv")
print("  Saved: channel_performance.csv")
print()

# ============================================
# CHANNEL QUALITY ANALYSIS
# ============================================

print("CHANNEL QUALITY ANALYSIS")
print("=" * 60)

print(f"  {'Channel':<18} {'Lead Rate':>10} "
      f"{'Conv Rate':>10} {'Avg Deal':>10} "
      f"{'ROI':>8} {'Cost/Lead':>10}")
print("  " + "-" * 70)

for ch, row in channel_perf.iterrows():
    roi_str = (
        f"{row['ROI']:.1f}x"
        if row["Total_Cost"] > 0
        else "N/A"
    )
    cpl_str = (
        f"${row['Cost_Per_Lead']:.2f}"
        if row["Total_Cost"] > 0
        else "$0.00"
    )
    print(f"  {ch:<18} {row['Lead_Rate']:>9.1f}% "
          f"{row['Conv_Rate']:>9.2f}% "
          f"${row['Avg_Deal']:>9,.0f} "
          f"{roi_str:>8} "
          f"{cpl_str:>10}")
print()

# Best and worst channels
best_conv    = channel_perf["Conv_Rate"].idxmax()
worst_conv   = channel_perf["Conv_Rate"].idxmin()
best_roi     = channel_perf[
    channel_perf["Total_Cost"] > 0
]["ROI"].idxmax()
best_revenue = channel_perf["Revenue"].idxmax()
best_volume  = channel_perf["Visitors"].idxmax()

print("  CHANNEL RANKINGS:")
print(f"    Best Conversion Rate:  {best_conv} "
      f"({channel_perf.loc[best_conv,'Conv_Rate']:.2f}%)")
print(f"    Best ROI:              {best_roi} "
      f"({channel_perf.loc[best_roi,'ROI']:.1f}x)")
print(f"    Most Revenue:          {best_revenue} "
      f"(${channel_perf.loc[best_revenue,'Revenue']:,.0f})")
print(f"    Most Traffic:          {best_volume} "
      f"({channel_perf.loc[best_volume,'Visitors']:,} visitors)")
print(f"    Worst Conversion:      {worst_conv} "
      f"({channel_perf.loc[worst_conv,'Conv_Rate']:.2f}%)")
print()

# ============================================
# PAID vs ORGANIC
# ============================================

print("PAID vs ORGANIC PERFORMANCE")
print("=" * 60)

paid_organic = df.groupby("is_paid").agg(
    Visitors    = ("is_visitor",   "sum"),
    Leads       = ("is_lead",      "sum"),
    MQLs        = ("is_mql",       "sum"),
    Customers   = ("is_customer",  "sum"),
    Revenue     = ("deal_value",   "sum"),
    Total_Cost  = ("visit_cost",   "sum"),
    Avg_Quality = ("quality_score","mean")
).round(2)

paid_organic["Conv_Rate"] = (
    paid_organic["Customers"]
    / paid_organic["Visitors"] * 100
).round(2)

paid_organic["Lead_Rate"] = (
    paid_organic["Leads"]
    / paid_organic["Visitors"] * 100
).round(2)

print(f"  {'Type':<12} {'Visitors':>9} {'Leads':>7} "
      f"{'Customers':>10} {'Lead%':>7} "
      f"{'Conv%':>7} {'Revenue':>12}")
print("  " + "-" * 66)

for ptype, row in paid_organic.iterrows():
    print(f"  {ptype:<12} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['Customers']):>10,} "
          f"{row['Lead_Rate']:>6.1f}% "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Revenue']:>11,.0f}")
print()

# ============================================
# CHANNEL FUNNEL BY STAGE
# ============================================

print("CHANNEL CONVERSION THROUGH FUNNEL")
print("=" * 60)

channel_funnel = df.groupby("channel").agg(
    Visitors  = ("is_visitor",    "sum"),
    Leads     = ("is_lead",       "sum"),
    MQLs      = ("is_mql",        "sum"),
    SQLs      = ("is_sql",        "sum"),
    Customers = ("is_customer",   "sum")
)

print(f"  {'Channel':<18} {'V→L%':>7} {'L→M%':>7} "
      f"{'M→S%':>7} {'S→C%':>7} {'Overall%':>9}")
print("  " + "-" * 60)

for ch, row in channel_funnel.iterrows():
    vl  = row["Leads"] / row["Visitors"] * 100
    lm  = (row["MQLs"] / row["Leads"] * 100
           if row["Leads"] > 0 else 0)
    ms  = (row["SQLs"] / row["MQLs"] * 100
           if row["MQLs"] > 0 else 0)
    sc  = (row["Customers"] / row["SQLs"] * 100
           if row["SQLs"] > 0 else 0)
    ov  = row["Customers"] / row["Visitors"] * 100
    print(f"  {ch:<18} {vl:>6.1f}% {lm:>6.1f}% "
          f"{ms:>6.1f}% {sc:>6.1f}% {ov:>8.2f}%")
print()

print("Channel analysis complete!")