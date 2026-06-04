
import pandas as pd
import numpy as np

print("=" * 60)
print("FUNNEL DATA CLEANING")
print("=" * 60)
print()

# STEP 1: Load data
print("STEP 1: Loading Raw Data")
print("-" * 40)

df = pd.read_csv("raw_funnel_data.csv")

print(f"  Rows loaded:        {len(df)}")
print(f"  Missing values:     {df.isnull().sum().sum()}")
print(f"  Duplicate rows:     {df.duplicated().sum()}")
print(f"  Negative pages:     {(df['pages_viewed'] < 0).sum()}")
print()

# STEP 2: Fix dates
print("STEP 2: Fixing Dates")
print("-" * 40)

df["visit_date"] = pd.to_datetime(
    df["visit_date"], format="mixed"
)
df["visit_year"]  = df["visit_date"].dt.year
df["visit_month"] = df["visit_date"].dt.month
df["visit_month_name"] = df["visit_date"].dt.strftime("%B")
df["visit_quarter"] = (
    "Q" + df["visit_date"].dt.quarter.astype(str)
)
df["week_of_year"] = df["visit_date"].dt.isocalendar().week

print("  Dates fixed and date features created")
print()

# STEP 3: Fix text
print("STEP 3: Fixing Text Formatting")
print("-" * 40)

df["channel"]     = df["channel"].str.strip().str.title()
df["industry"]    = df["industry"].str.strip().str.title()
df["final_stage"] = df["final_stage"].str.strip().str.title()
df["campaign"]    = df["campaign"].str.strip()

print("  Fixed: channel, industry, final_stage, campaign")
print()

# STEP 4: Handle missing values
print("STEP 4: Handling Missing Values")
print("-" * 40)

missing_industry = df["industry"].isnull().sum()
df["industry"]   = df["industry"].fillna("Unknown")

missing_size     = df["company_size"].isnull().sum()
df["company_size"] = df["company_size"].fillna("Unknown")

missing_campaign = df["campaign"].isnull().sum()
df["campaign"]   = df["campaign"].fillna("Unknown")

print(f"  Fixed {missing_industry} missing industries")
print(f"  Fixed {missing_size} missing company sizes")
print(f"  Fixed {missing_campaign} missing campaigns")
print(f"  Remaining missing: {df.isnull().sum().sum()}")
print()

# STEP 5: Fix negative values
print("STEP 5: Fixing Negative Values")
print("-" * 40)

neg_count           = (df["pages_viewed"] < 0).sum()
df["pages_viewed"]  = df["pages_viewed"].abs()
df["time_on_site"]  = df["time_on_site"].abs()

print(f"  Fixed {neg_count} negative page values")
print()

# STEP 6: Remove duplicates
print("STEP 6: Removing Duplicates")
print("-" * 40)

dup_count = df.duplicated().sum()
df        = df.drop_duplicates()
df        = df.reset_index(drop=True)

print(f"  Removed {dup_count} duplicates")
print(f"  Records remaining: {len(df)}")
print()

# STEP 7: Create analysis columns
print("STEP 7: Creating Analysis Columns")
print("-" * 40)

# Funnel stage order
stage_order = {
    "Visitor":     1,
    "Lead":        2,
    "Mql":         3,
    "Sql":         4,
    "Opportunity": 5,
    "Customer":    6
}
df["stage_number"] = df["final_stage"].map(stage_order)

# Engagement score
df["engagement_score"] = (
    (df["pages_viewed"] * 5)
    + (df["time_on_site"] * 2)
    + (df["session_count"] * 8)
)
df["engagement_score"] = df["engagement_score"].clip(0, 100)

# Revenue flag
df["has_revenue"] = (df["deal_value"] > 0).astype(int)

# Paid vs organic
paid_channels = ["Google Ads", "Facebook Ads",
                 "LinkedIn Ads", "Social Media"]
df["is_paid"] = df["channel"].apply(
    lambda x: "Paid" if x in paid_channels else "Organic"
)

# Cost per lead
df["cost_per_lead"] = df.apply(
    lambda row: row["visit_cost"]
    if row["is_lead"] == 1 else 0,
    axis=1
)

print("  Created: stage_number, engagement_score")
print("  Created: has_revenue, is_paid, cost_per_lead")
print()

# STEP 8: Validate
print("STEP 8: Validating Data")
print("-" * 40)

issues = []

if df["pages_viewed"].min() < 0:
    issues.append("Negative pages remain")
if df["deal_value"].min() < 0:
    issues.append("Negative deal values")
if df.isnull().sum().sum() > 50:
    issues.append("Too many missing values")

if len(issues) == 0:
    print("  All validation checks passed!")
else:
    for issue in issues:
        print(f"  WARNING: {issue}")
print()

# Summary
print("=" * 60)
print("CLEANING COMPLETE")
print("=" * 60)

total     = len(df)
visitors  = df["is_visitor"].sum()
leads     = df["is_lead"].sum()
mqls      = df["is_mql"].sum()
sqls      = df["is_sql"].sum()
opps      = df["is_opportunity"].sum()
customers = df["is_customer"].sum()

print(f"  Total Records:  {total:,}")
print()
print("  Funnel Summary:")
print(f"    Visitors:      {int(visitors):,}")
print(f"    Leads:         {int(leads):,}")
print(f"    MQLs:          {int(mqls):,}")
print(f"    SQLs:          {int(sqls):,}")
print(f"    Opportunities: {int(opps):,}")
print(f"    Customers:     {int(customers):,}")
print()

# Save
df.to_csv("funnel_clean.csv", index=False)
print("  Saved: funnel_clean.csv")