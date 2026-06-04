
import pandas as pd
import numpy as np

print("=" * 60)
print("MARKETING FUNNEL ANALYSIS")
print("=" * 60)
print()

# Load data
df = pd.read_csv("funnel_clean.csv")

visitors  = int(df["is_visitor"].sum())
leads     = int(df["is_lead"].sum())
mqls      = int(df["is_mql"].sum())
sqls      = int(df["is_sql"].sum())
opps      = int(df["is_opportunity"].sum())
customers = int(df["is_customer"].sum())

total_revenue = df["deal_value"].sum()
avg_deal      = df[df["is_customer"] == 1]["deal_value"].mean()
total_cost    = df["visit_cost"].sum()

# ============================================
# OVERALL FUNNEL METRICS
# ============================================

print("OVERALL FUNNEL PERFORMANCE")
print("=" * 60)
print()

# Conversion rates between stages
visitor_to_lead = leads / visitors * 100
lead_to_mql     = mqls / leads * 100
mql_to_sql      = sqls / mqls * 100
sql_to_opp      = opps / sqls * 100
opp_to_cust     = customers / opps * 100
overall_conv    = customers / visitors * 100

print(f"  {'Stage':<20} {'Count':>8} {'Conv Rate':>12} {'Drop Off':>10}")
print("  " + "-" * 54)
print(f"  {'Visitors':<20} {visitors:>8,} {'':>12} {'':>10}")
print(f"  {'Leads':<20} {leads:>8,} {visitor_to_lead:>10.1f}% "
      f"{100-visitor_to_lead:>8.1f}%")
print(f"  {'MQLs':<20} {mqls:>8,} {lead_to_mql:>10.1f}% "
      f"{100-lead_to_mql:>8.1f}%")
print(f"  {'SQLs':<20} {sqls:>8,} {mql_to_sql:>10.1f}% "
      f"{100-mql_to_sql:>8.1f}%")
print(f"  {'Opportunities':<20} {opps:>8,} {sql_to_opp:>10.1f}% "
      f"{100-sql_to_opp:>8.1f}%")
print(f"  {'Customers':<20} {customers:>8,} {opp_to_cust:>10.1f}% "
      f"{100-opp_to_cust:>8.1f}%")
print()
print(f"  Overall Conversion (Visitor to Customer): "
      f"{overall_conv:.2f}%")
print()

# Revenue and cost metrics
print("REVENUE AND COST METRICS")
print("=" * 60)
print(f"  Total Revenue:          ${total_revenue:>12,.0f}")
print(f"  Average Deal Value:     ${avg_deal:>12,.0f}")
print(f"  Total Marketing Cost:   ${total_cost:>12,.0f}")
print(f"  Revenue/Cost Ratio:     {total_revenue/total_cost:>12.1f}x")
print(f"  Cost Per Lead:          ${total_cost/leads:>12,.2f}")
print(f"  Cost Per Customer:      ${total_cost/customers:>12,.0f}")
print(f"  Revenue Per Lead:       ${total_revenue/leads:>12,.0f}")
print()

# Save funnel summary
funnel_summary = pd.DataFrame({
    "Stage":       ["Visitors","Leads","MQLs","SQLs",
                    "Opportunities","Customers"],
    "Count":       [visitors, leads, mqls, sqls, opps, customers],
    "Conv_Rate":   [100, visitor_to_lead, lead_to_mql,
                    mql_to_sql, sql_to_opp, opp_to_cust],
    "Drop_Off":    [0, 100-visitor_to_lead, 100-lead_to_mql,
                    100-mql_to_sql, 100-sql_to_opp,
                    100-opp_to_cust]
})
funnel_summary.to_csv("funnel_summary.csv", index=False)
print("  Saved: funnel_summary.csv")
print()

# ============================================
# MONTHLY FUNNEL TRENDS
# ============================================

print("MONTHLY FUNNEL TRENDS")
print("=" * 60)

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly = df.groupby("visit_month_name").agg(
    Visitors    = ("is_visitor",     "sum"),
    Leads       = ("is_lead",        "sum"),
    MQLs        = ("is_mql",         "sum"),
    SQLs        = ("is_sql",         "sum"),
    Customers   = ("is_customer",    "sum"),
    Revenue     = ("deal_value",     "sum"),
    Total_Cost  = ("visit_cost",     "sum")
).round(2)

monthly["Conv_Rate"] = (
    monthly["Customers"] / monthly["Visitors"] * 100
).round(2)

# Sort by month order
existing_months = [
    m for m in month_order
    if m in monthly.index
]
monthly = monthly.reindex(existing_months)

print(f"  {'Month':<12} {'Visitors':>9} {'Leads':>7} "
      f"{'MQLs':>6} {'Customers':>10} {'Conv%':>7} "
      f"{'Revenue':>12}")
print("  " + "-" * 67)

for month, row in monthly.iterrows():
    print(f"  {month:<12} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['MQLs']):>6,} "
          f"{int(row['Customers']):>10,} "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Revenue']:>11,.0f}")
print()

monthly.to_csv("monthly_funnel.csv")
print("  Saved: monthly_funnel.csv")
print()

# ============================================
# QUARTERLY FUNNEL PERFORMANCE
# ============================================

print("QUARTERLY FUNNEL PERFORMANCE")
print("=" * 60)

quarterly = df.groupby("visit_quarter").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    MQLs      = ("is_mql",      "sum"),
    SQLs      = ("is_sql",      "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum"),
    Cost      = ("visit_cost",  "sum")
).round(2)

quarterly["Conv_Rate"] = (
    quarterly["Customers"] / quarterly["Visitors"] * 100
).round(2)
quarterly["ROI"] = (
    (quarterly["Revenue"] - quarterly["Cost"])
    / quarterly["Cost"]
).round(2)

print(f"  {'Quarter':<10} {'Visitors':>9} {'Leads':>7} "
      f"{'Customers':>10} {'Conv%':>7} "
      f"{'Revenue':>12} {'ROI':>6}")
print("  " + "-" * 65)

for q, row in quarterly.iterrows():
    print(f"  {q:<10} {int(row['Visitors']):>9,} "
          f"{int(row['Leads']):>7,} "
          f"{int(row['Customers']):>10,} "
          f"{row['Conv_Rate']:>6.2f}% "
          f"${row['Revenue']:>11,.0f} "
          f"{row['ROI']:>5.1f}x")
print()

quarterly.to_csv("quarterly_funnel.csv")
print("  Saved: quarterly_funnel.csv")
print()

# ============================================
# DROP-OFF ANALYSIS
# ============================================

print("DROP-OFF ANALYSIS BY STAGE")
print("=" * 60)

stage_data = [
    ("Visitor to Lead",        visitors, leads),
    ("Lead to MQL",            leads,    mqls),
    ("MQL to SQL",             mqls,     sqls),
    ("SQL to Opportunity",     sqls,     opps),
    ("Opportunity to Customer",opps,     customers)
]

print(f"  {'Stage Transition':<30} {'From':>8} "
      f"{'To':>8} {'Lost':>8} {'Lost%':>8}")
print("  " + "-" * 66)

for label, from_count, to_count in stage_data:
    lost     = from_count - to_count
    lost_pct = lost / from_count * 100
    print(f"  {label:<30} {from_count:>8,} "
          f"{to_count:>8,} {lost:>8,} "
          f"{lost_pct:>7.1f}%")
print()

# Find biggest drop-off
biggest_drop = max(
    stage_data,
    key=lambda x: (x[1] - x[2]) / x[1]
)
print(f"  BIGGEST DROP-OFF: {biggest_drop[0]}")
drop_pct = (biggest_drop[1] - biggest_drop[2]) / biggest_drop[1] * 100
print(f"  Losing {drop_pct:.1f}% of leads at this stage")
print()

# ============================================
# ENGAGEMENT ANALYSIS
# ============================================

print("ENGAGEMENT METRICS BY FINAL STAGE")
print("=" * 60)

engagement = df.groupby("final_stage").agg(
    Count        = ("record_id",      "count"),
    Avg_Pages    = ("pages_viewed",   "mean"),
    Avg_Time     = ("time_on_site",   "mean"),
    Avg_Sessions = ("session_count",  "mean"),
    Avg_Score    = ("quality_score",  "mean")
).round(2)

stage_order_map = {
    "Visitor":1,"Lead":2,"Mql":3,"Sql":4,
    "Opportunity":5,"Customer":6
}
engagement = engagement.sort_values(
    by="Count",
    key=lambda x: x.index.map(
        lambda s: stage_order_map.get(s, 99)
    )
)

print(f"  {'Stage':<14} {'Count':>7} {'Avg Pages':>10} "
      f"{'Avg Time':>10} {'Avg Score':>10}")
print("  " + "-" * 55)

for stage, row in engagement.iterrows():
    print(f"  {stage:<14} {int(row['Count']):>7,} "
          f"{row['Avg_Pages']:>10.1f} "
          f"{row['Avg_Time']:>9.1f}m "
          f"{row['Avg_Score']:>10.1f}")
print()

print("Funnel analysis complete!")