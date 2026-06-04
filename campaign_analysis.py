
import pandas as pd
import numpy as np

print("=" * 60)
print("CAMPAIGN PERFORMANCE ANALYSIS")
print("=" * 60)
print()

# Load data
df = pd.read_csv("funnel_clean.csv")

total_visitors = int(df["is_visitor"].sum())
total_revenue  = df["deal_value"].sum()

# ============================================
# CAMPAIGN OVERVIEW
# ============================================

print("CAMPAIGN PERFORMANCE OVERVIEW")
print("=" * 60)

campaign_perf = df.groupby("campaign").agg(
    Visitors    = ("is_visitor",   "sum"),
    Leads       = ("is_lead",      "sum"),
    MQLs        = ("is_mql",       "sum"),
    SQLs        = ("is_sql",       "sum"),
    Customers   = ("is_customer",  "sum"),
    Revenue     = ("deal_value",   "sum"),
    Total_Cost  = ("visit_cost",   "sum"),
    Avg_Quality = ("quality_score","mean")
).round(2)

campaign_perf["Conv_Rate"]    = (
    campaign_perf["Customers"]
    / campaign_perf["Visitors"] * 100
).round(2)

campaign_perf["Lead_Rate"]    = (
    campaign_perf["Leads"]
    / campaign_perf["Visitors"] * 100
).round(2)

campaign_perf["Revenue_Pct"]  = (
    campaign_perf["Revenue"] / total_revenue * 100
).round(1)

campaign_perf["Cost_Per_Lead"] = (
    campaign_perf["Total_Cost"]
    / campaign_perf["Leads"].replace(0, 1)
).round(2)

campaign_perf["ROI"] = (
    (campaign_perf["Revenue"] - campaign_perf["Total_Cost"])
    / campaign_perf["Total_Cost"].replace(0, 1)
).round(1)

campaign_perf = campaign_perf.sort_values(
    "Revenue", ascending=False
)

print(f"  {'Campaign':<25} {'Visitors':>9} "
      f"{'Leads':>7} {'Cust':>6} "
      f"{'Conv%':>7} {'Revenue':>12}")
print("  " + "-" * 70)

for camp, row in campaign_perf.iterrows():
    print(f"  {str(camp):<25} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['Customers']):>6,} "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Revenue']:>11,.0f}")
print()

campaign_perf.to_csv("campaign_performance.csv")
print("  Saved: campaign_performance.csv")
print()

# ============================================
# BEST AND WORST CAMPAIGNS
# ============================================

print("CAMPAIGN RANKINGS")
print("=" * 60)

best_conv    = campaign_perf["Conv_Rate"].idxmax()
worst_conv   = campaign_perf["Conv_Rate"].idxmin()
best_revenue = campaign_perf["Revenue"].idxmax()
best_leads   = campaign_perf["Lead_Rate"].idxmax()
best_volume  = campaign_perf["Visitors"].idxmax()

print(f"  Best Conversion Rate:  {best_conv}")
print(f"    Rate: {campaign_perf.loc[best_conv,'Conv_Rate']:.2f}%")
print()
print(f"  Most Revenue:          {best_revenue}")
print(f"    Revenue: ${campaign_perf.loc[best_revenue,'Revenue']:,.0f}")
print()
print(f"  Best Lead Rate:        {best_leads}")
print(f"    Lead Rate: {campaign_perf.loc[best_leads,'Lead_Rate']:.1f}%")
print()
print(f"  Most Traffic:          {best_volume}")
print(f"    Visitors: {campaign_perf.loc[best_volume,'Visitors']:,}")
print()
print(f"  Worst Conversion:      {worst_conv}")
print(f"    Rate: {campaign_perf.loc[worst_conv,'Conv_Rate']:.2f}%")
print()

# ============================================
# INDUSTRY ANALYSIS
# ============================================

print("CONVERSION BY INDUSTRY")
print("=" * 60)

industry_perf = df.groupby("industry").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum"),
    Avg_Deal  = ("deal_value",  "mean")
).round(2)

industry_perf["Conv_Rate"] = (
    industry_perf["Customers"]
    / industry_perf["Visitors"] * 100
).round(2)

industry_perf["Lead_Rate"] = (
    industry_perf["Leads"]
    / industry_perf["Visitors"] * 100
).round(2)

industry_perf = industry_perf.sort_values(
    "Revenue", ascending=False
)

print(f"  {'Industry':<15} {'Visitors':>9} {'Leads':>7} "
      f"{'Cust':>6} {'Conv%':>7} {'Revenue':>12}")
print("  " + "-" * 60)

for ind, row in industry_perf.iterrows():
    print(f"  {ind:<15} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['Customers']):>6,} "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Revenue']:>11,.0f}")
print()

industry_perf.to_csv("industry_performance.csv")
print("  Saved: industry_performance.csv")
print()

# ============================================
# COMPANY SIZE ANALYSIS
# ============================================

print("CONVERSION BY COMPANY SIZE")
print("=" * 60)

size_order = ["1-10","11-50","51-200","201-500","500+","Unknown"]

size_perf = df.groupby("company_size").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
).round(2)

size_perf["Conv_Rate"] = (
    size_perf["Customers"]
    / size_perf["Visitors"] * 100
).round(2)

size_perf["Avg_Deal"] = (
    size_perf["Revenue"]
    / size_perf["Customers"].replace(0, 1)
).round(0)

size_perf = size_perf.reindex(
    [s for s in size_order if s in size_perf.index]
)

print(f"  {'Company Size':<14} {'Visitors':>9} {'Leads':>7} "
      f"{'Cust':>6} {'Conv%':>7} {'Avg Deal':>10}")
print("  " + "-" * 57)

for size, row in size_perf.iterrows():
    print(f"  {size:<14} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['Customers']):>6,} "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Avg_Deal']:>9,.0f}")
print()

size_perf.to_csv("size_performance.csv")
print("  Saved: size_performance.csv")
print()

# ============================================
# LEAD SOURCE ANALYSIS
# ============================================

print("CONVERSION BY LEAD SOURCE")
print("=" * 60)

source_perf = df.groupby("lead_source").agg(
    Count     = ("record_id",   "count"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
).round(2)

source_perf["Lead_Rate"] = (
    source_perf["Leads"]
    / source_perf["Count"] * 100
).round(2)

source_perf["Conv_Rate"] = (
    source_perf["Customers"]
    / source_perf["Count"] * 100
).round(2)

source_perf = source_perf.sort_values(
    "Leads", ascending=False
)

print(f"  {'Lead Source':<20} {'Count':>7} {'Leads':>7} "
      f"{'Lead%':>7} {'Cust':>6} {'Conv%':>7}")
print("  " + "-" * 58)

for source, row in source_perf.iterrows():
    print(f"  {source:<20} {int(row['Count']):>7,} "
          f"{int(row['Leads']):>7,} "
          f"{row['Lead_Rate']:>6.1f}% "
          f"{int(row['Customers']):>6,} "
          f"{row['Conv_Rate']:>6.2f}%")
print()

source_perf.to_csv("source_performance.csv")
print("  Saved: source_performance.csv")
print()

print("Campaign analysis complete!")