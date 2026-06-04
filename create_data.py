# ============================================
# CREATE MARKETING FUNNEL DATA - FIXED
# ============================================

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

print("=" * 60)
print("CREATING MARKETING FUNNEL DATA")
print("=" * 60)
print()

# ============================================
# COMPANY: DigitalBoost Agency
# Analyzing lead funnel for 2023
# ============================================

start_date = datetime(2023, 1, 1)
end_date   = datetime(2023, 12, 31)

# Marketing channels
channels = {
    "Google Ads":     {"quality": 0.65, "cost_per_click": 3.50},
    "Facebook Ads":   {"quality": 0.45, "cost_per_click": 1.80},
    "Organic Search": {"quality": 0.75, "cost_per_click": 0.00},
    "Email":          {"quality": 0.80, "cost_per_click": 0.20},
    "LinkedIn Ads":   {"quality": 0.70, "cost_per_click": 8.50},
    "Referral":       {"quality": 0.85, "cost_per_click": 0.00},
    "Direct":         {"quality": 0.72, "cost_per_click": 0.00},
    "Social Media":   {"quality": 0.40, "cost_per_click": 0.50}
}

# Campaigns
campaigns = [
    "Brand Awareness Q1",
    "Lead Gen Spring",
    "Product Launch",
    "Summer Sale",
    "Retargeting Q3",
    "Year End Push",
    "Competitor Conquest",
    "Always On"
]

# Industries
industries = [
    "Technology",
    "Healthcare",
    "Finance",
    "Retail",
    "Education",
    "Manufacturing",
    "Real Estate",
    "Consulting"
]

# Lead sources
lead_sources = [
    "Website Form",
    "Landing Page",
    "Chatbot",
    "Phone Call",
    "Live Chat",
    "Content Download",
    "Webinar",
    "Demo Request"
]

# Company sizes
company_sizes = [
    "1-10",
    "11-50",
    "51-200",
    "201-500",
    "500+"
]

records   = []
n_records = 5000

print(f"Generating {n_records} funnel records...")

for i in range(n_records):

    # Record ID
    record_id = f"LEAD{str(i + 1).zfill(5)}"

    # Date
    days_range   = (end_date - start_date).days
    random_days  = random.randint(0, days_range)
    visit_date   = start_date + timedelta(days=random_days)

    # Month and quarter
    month_name = visit_date.strftime("%B")
    quarter    = "Q" + str((visit_date.month - 1) // 3 + 1)

    # Channel
    channel_name = random.choices(
        list(channels.keys()),
        weights=[0.22, 0.20, 0.18, 0.12,
                 0.10, 0.08, 0.06, 0.04]
    )[0]
    channel_info = channels[channel_name]

    # Campaign
    campaign = random.choices(
        campaigns,
        weights=[0.10, 0.15, 0.12, 0.10,
                 0.12, 0.15, 0.08, 0.18]
    )[0]

    # Industry
    industry = random.choice(industries)

    # Lead source
    lead_source = random.choice(lead_sources)

    # Company size
    company_size = random.choices(
        company_sizes,
        weights=[0.20, 0.30, 0.25, 0.15, 0.10]
    )[0]

    # Pages viewed
    pages_viewed = max(1, int(np.random.poisson(4)))

    # Time on site (minutes)
    time_on_site = max(
        0.5, round(np.random.exponential(5), 1)
    )

    # Session count
    session_count = max(1, int(np.random.poisson(2)))

    # Quality score
    quality_base  = channel_info["quality"]
    quality_score = int(np.clip(
        np.random.normal(quality_base * 100, 15),
        1, 100
    ))

    # Cost per click
    cpc = channel_info["cost_per_click"]

    # ============================================
    # FUNNEL PROGRESSION
    # ============================================

    # Stage 1: Visitor (everyone)
    is_visitor = 1

    # Stage 2: Lead
    lead_prob = 0.12
    if pages_viewed > 5:
        lead_prob += 0.08
    if time_on_site > 8:
        lead_prob += 0.05
    if session_count > 2:
        lead_prob += 0.05
    if quality_score > 70:
        lead_prob += 0.05

    is_lead = 1 if random.random() < lead_prob else 0

    # Stage 3: MQL
    mql_prob = 0.50 if is_lead else 0
    if quality_score > 75:
        mql_prob += 0.10
    if pages_viewed > 7:
        mql_prob += 0.05

    is_mql = (
        1 if (is_lead and random.random() < mql_prob)
        else 0
    )

    # Stage 4: SQL
    sql_prob = 0.45 if is_mql else 0
    if quality_score > 80:
        sql_prob += 0.10
    if company_size in ["201-500", "500+"]:
        sql_prob += 0.08

    is_sql = (
        1 if (is_mql and random.random() < sql_prob)
        else 0
    )

    # Stage 5: Opportunity
    opp_prob = 0.60 if is_sql else 0
    if quality_score > 85:
        opp_prob += 0.10

    is_opportunity = (
        1 if (is_sql and random.random() < opp_prob)
        else 0
    )

    # Stage 6: Customer
    cust_prob = 0.55 if is_opportunity else 0
    if channel_name in ["Referral", "Email",
                        "Organic Search"]:
        cust_prob += 0.10

    is_customer = (
        1 if (is_opportunity and random.random() < cust_prob)
        else 0
    )

    # Final stage
    if is_customer:
        final_stage = "Customer"
    elif is_opportunity:
        final_stage = "Opportunity"
    elif is_sql:
        final_stage = "SQL"
    elif is_mql:
        final_stage = "MQL"
    elif is_lead:
        final_stage = "Lead"
    else:
        final_stage = "Visitor"

    # Deal value
    if is_customer:
        deal_value = random.choices(
            [500, 1000, 2500, 5000, 10000, 25000],
            weights=[0.20, 0.25, 0.25, 0.15, 0.10, 0.05]
        )[0]
        deal_value = deal_value * random.uniform(0.8, 1.2)
    else:
        deal_value = 0

    # Days to convert
    if is_customer:
        days_to_convert = random.randint(7, 90)
    else:
        days_to_convert = None

    # Visit cost
    if channel_name in ["Google Ads", "Facebook Ads",
                        "LinkedIn Ads", "Social Media"]:
        visit_cost = round(
            cpc * random.uniform(0.8, 1.2), 2
        )
    elif channel_name == "Email":
        visit_cost = round(cpc, 2)
    else:
        visit_cost = 0.00

    records.append({
        "record_id":       record_id,
        "visit_date":      visit_date.strftime("%Y-%m-%d"),
        "month":           month_name,
        "quarter":         quarter,
        "channel":         channel_name,
        "campaign":        campaign,
        "industry":        industry,
        "company_size":    company_size,
        "lead_source":     lead_source,
        "pages_viewed":    pages_viewed,
        "time_on_site":    time_on_site,
        "session_count":   session_count,
        "quality_score":   quality_score,
        "visit_cost":      visit_cost,
        "is_visitor":      is_visitor,
        "is_lead":         is_lead,
        "is_mql":          is_mql,
        "is_sql":          is_sql,
        "is_opportunity":  is_opportunity,
        "is_customer":     is_customer,
        "final_stage":     final_stage,
        "deal_value":      round(deal_value, 2),
        "days_to_convert": days_to_convert
    })

# Create DataFrames
clean_df = pd.DataFrame(records)
messy_df = clean_df.copy()

# ============================================
# ADD DATA PROBLEMS
# ============================================

# Problem 1: Missing values
missing_idx = random.sample(range(n_records), 80)
for idx in missing_idx[:30]:
    messy_df.loc[idx, "industry"] = None
for idx in missing_idx[30:55]:
    messy_df.loc[idx, "company_size"] = None
for idx in missing_idx[55:]:
    messy_df.loc[idx, "campaign"] = None

# Problem 2: Inconsistent text formatting
text_idx = random.sample(range(n_records), 40)

# Make channel lowercase
for idx in text_idx[:15]:
    messy_df.loc[idx, "channel"] = (
        messy_df.loc[idx, "channel"].lower()
    )

# Make industry uppercase
# FIX: Check if value is a string before calling upper()
for idx in text_idx[15:30]:
    current_val = messy_df.loc[idx, "industry"]
    if isinstance(current_val, str):
        messy_df.loc[idx, "industry"] = current_val.upper()

# Add spaces to final_stage
for idx in text_idx[30:]:
    messy_df.loc[idx, "final_stage"] = (
        "  "
        + str(messy_df.loc[idx, "final_stage"])
        + "  "
    )

# Problem 3: Negative page values
neg_idx = random.sample(range(n_records), 10)
for idx in neg_idx:
    messy_df.loc[idx, "pages_viewed"] = (
        -messy_df.loc[idx, "pages_viewed"]
    )

# Problem 4: Duplicate records
dup_idx    = random.sample(range(n_records), 20)
duplicates = messy_df.iloc[dup_idx].copy()
messy_df   = pd.concat(
    [messy_df, duplicates], ignore_index=True
)

# Save files
messy_df.to_csv("raw_funnel_data.csv", index=False)
clean_df.to_csv("clean_reference.csv",  index=False)

# Summary
total      = len(clean_df)
visitors   = int(clean_df["is_visitor"].sum())
leads      = int(clean_df["is_lead"].sum())
mqls       = int(clean_df["is_mql"].sum())
sqls       = int(clean_df["is_sql"].sum())
opps       = int(clean_df["is_opportunity"].sum())
customers  = int(clean_df["is_customer"].sum())
total_rev  = clean_df["deal_value"].sum()

print()
print("FUNNEL SUMMARY")
print("-" * 40)
print(f"  Visitors:      {visitors:>6,}")
print(f"  Leads:         {leads:>6,}")
print(f"  MQLs:          {mqls:>6,}")
print(f"  SQLs:          {sqls:>6,}")
print(f"  Opportunities: {opps:>6,}")
print(f"  Customers:     {customers:>6,}")
print(f"  Revenue:       ${total_rev:>10,.0f}")
print()
print(f"  Visitor to Lead:    {leads/visitors*100:.1f}%")
print(f"  Lead to Customer:   {customers/leads*100:.1f}%")
print(f"  Overall Conversion: {customers/visitors*100:.2f}%")
print()
print("Problems added to raw data:")
print("  80 missing values")
print("  40 inconsistent text formats")
print("  10 negative page values")
print("  20 duplicate records")
print()
print("Files saved:")
print("  raw_funnel_data.csv")
print("  clean_reference.csv")
print()
print("Preview:")
print(clean_df.head())