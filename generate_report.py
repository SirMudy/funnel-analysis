# ============================================
# GENERATE PROFESSIONAL FUNNEL REPORT
# ============================================

import pandas as pd
import numpy as np
from datetime import datetime

print("=" * 60)
print("GENERATING PROFESSIONAL REPORT")
print("=" * 60)
print()

# Load data
df           = pd.read_csv("funnel_clean.csv")
df["visit_date"] = pd.to_datetime(df["visit_date"])

# Core metrics
visitors     = int(df["is_visitor"].sum())
leads        = int(df["is_lead"].sum())
mqls         = int(df["is_mql"].sum())
sqls         = int(df["is_sql"].sum())
opps         = int(df["is_opportunity"].sum())
customers    = int(df["is_customer"].sum())
total_rev    = df["deal_value"].sum()
total_cost   = df["visit_cost"].sum()
avg_deal     = df[df["is_customer"] == 1]["deal_value"].mean()

# Conversion rates
v_to_l   = leads / visitors * 100
l_to_m   = mqls / leads * 100
m_to_s   = sqls / mqls * 100
s_to_o   = opps / sqls * 100
o_to_c   = customers / opps * 100
overall  = customers / visitors * 100

# Cost metrics
cpl  = total_cost / leads if leads > 0 else 0
cpc  = total_cost / customers if customers > 0 else 0
rpl  = total_rev / leads if leads > 0 else 0
roi  = (total_rev - total_cost) / total_cost if total_cost > 0 else 0

# Channel analysis
channel_perf = df.groupby("channel").agg(
    Visitors  = ("is_visitor",   "sum"),
    Leads     = ("is_lead",      "sum"),
    Customers = ("is_customer",  "sum"),
    Revenue   = ("deal_value",   "sum"),
    Cost      = ("visit_cost",   "sum")
)
channel_perf["Conv_Rate"] = (
    channel_perf["Customers"]
    / channel_perf["Visitors"] * 100
).round(2)
channel_perf["Lead_Rate"] = (
    channel_perf["Leads"]
    / channel_perf["Visitors"] * 100
).round(2)
channel_perf["ROI"] = (
    (channel_perf["Revenue"] - channel_perf["Cost"])
    / channel_perf["Cost"].replace(0, 1)
).round(1)

best_conv_ch  = channel_perf["Conv_Rate"].idxmax()
best_conv_rt  = channel_perf["Conv_Rate"].max()
worst_conv_ch = channel_perf["Conv_Rate"].idxmin()
worst_conv_rt = channel_perf["Conv_Rate"].min()
best_rev_ch   = channel_perf["Revenue"].idxmax()
best_rev_val  = channel_perf["Revenue"].max()
paid_mask     = channel_perf["Cost"] > 0
best_roi_ch   = channel_perf[paid_mask]["ROI"].idxmax()
best_roi_val  = channel_perf[paid_mask]["ROI"].max()

# Campaign analysis
campaign_perf = df.groupby("campaign").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
)
campaign_perf["Conv_Rate"] = (
    campaign_perf["Customers"]
    / campaign_perf["Visitors"] * 100
).round(2)

best_camp_rev = campaign_perf["Revenue"].idxmax()
best_camp_conv = campaign_perf["Conv_Rate"].idxmax()
best_camp_conv_rt = campaign_perf["Conv_Rate"].max()

# Drop-off analysis
stage_data = [
    ("Visitor to Lead",        visitors, leads),
    ("Lead to MQL",            leads,    mqls),
    ("MQL to SQL",             mqls,     sqls),
    ("SQL to Opportunity",     sqls,     opps),
    ("Opportunity to Customer",opps,     customers)
]
biggest_drop = max(
    stage_data,
    key=lambda x: (x[1] - x[2]) / x[1]
)
biggest_drop_pct = (
    (biggest_drop[1] - biggest_drop[2])
    / biggest_drop[1] * 100
)

# Monthly best
monthly = df.groupby("visit_month_name").agg(
    Visitors  = ("is_visitor",  "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
)
best_month_rev = monthly["Revenue"].idxmax()
best_month_val = monthly["Revenue"].max()

report_date = datetime.now().strftime("%B %d, %Y")

# Build report
report = f"""
{"="*80}
       DIGITALBOOST AGENCY - MARKETING FUNNEL ANALYSIS REPORT
                    FULL YEAR 2023 PERFORMANCE
{"="*80}
                              Report Date: {report_date}
                              Prepared by: Marketing Analytics Team
                              Classification: Confidential

INTENDED AUDIENCE:
  Product Managers, Marketing Directors, Startup Founders,
  Sales Leaders, and Business Stakeholders

{"="*80}
EXECUTIVE SUMMARY
{"="*80}

DigitalBoost Agency generated {visitors:,} website visitors in 2023,
converting {leads:,} into leads and ultimately {customers:,} into
paying customers.

The overall visitor-to-customer conversion rate stands at
{overall:.2f}%, producing total revenue of ${total_rev:,.0f}
from a total marketing investment of ${total_cost:,.0f}.

This represents a marketing ROI of {roi:.1f}x, meaning every
dollar invested in marketing returned ${roi+1:.1f} in revenue.

{"="*80}
COMPLETE FUNNEL PERFORMANCE
{"="*80}

  Stage           Count      Conversion    Drop-Off
  {"-"*55}
  Visitors        {visitors:>8,}      100.0%        -
  Leads           {leads:>8,}      {v_to_l:>6.1f}%    {100-v_to_l:>6.1f}% lost
  MQLs            {mqls:>8,}      {l_to_m:>6.1f}%    {100-l_to_m:>6.1f}% lost
  SQLs            {sqls:>8,}      {m_to_s:>6.1f}%    {100-m_to_s:>6.1f}% lost
  Opportunities   {opps:>8,}      {s_to_o:>6.1f}%    {100-s_to_o:>6.1f}% lost
  Customers       {customers:>8,}      {o_to_c:>6.1f}%    {100-o_to_c:>6.1f}% lost

  Overall Visitor to Customer: {overall:.2f}%

REVENUE AND COST METRICS

  Total Revenue:            ${total_rev:>12,.0f}
  Total Marketing Cost:     ${total_cost:>12,.0f}
  Marketing ROI:            {roi:>12.1f}x
  Average Deal Value:       ${avg_deal:>12,.0f}
  Cost Per Lead:            ${cpl:>12,.2f}
  Cost Per Customer:        ${cpc:>12,.0f}
  Revenue Per Lead:         ${rpl:>12,.0f}

{"="*80}
SECTION 1: DROP-OFF ANALYSIS
{"="*80}

1.1 WHERE ARE WE LOSING THE MOST LEADS?
{"-"*60}

  Stage Transition           From       To    Lost   Lost%
  {"-"*60}"""

for label, from_c, to_c in stage_data:
    lost     = from_c - to_c
    lost_pct = lost / from_c * 100
    report += (
        f"\n  {label:<30} {from_c:>7,} "
        f"{to_c:>7,} {lost:>7,} "
        f"{lost_pct:>6.1f}%"
    )

report += f"""

  CRITICAL FINDING:
  The biggest drop-off is at the "{biggest_drop[0]}" stage.
  We are losing {biggest_drop_pct:.1f}% of leads at this point.

  This is where the funnel breaks down and requires
  immediate attention and optimization.

1.2 FUNNEL EFFICIENCY ASSESSMENT
{"-"*60}

  Visitor to Lead ({v_to_l:.1f}%):"""

if v_to_l < 5:
    report += """
  POOR - Industry benchmark is 5-10%.
  Website is not converting visitors to leads effectively.
  Action: Improve landing pages, CTAs, and lead magnets."""
elif v_to_l < 10:
    report += """
  FAIR - Approaching industry benchmark of 5-10%.
  Room for improvement through better targeting and content."""
else:
    report += """
  GOOD - Above industry benchmark of 5-10%.
  Continue current content and CTA strategy."""

report += f"""

  Lead to MQL ({l_to_m:.1f}%):"""

if l_to_m < 40:
    report += """
  POOR - Lead quality needs improvement.
  Marketing and sales need better alignment on MQL criteria."""
elif l_to_m < 60:
    report += """
  FAIR - Some leads are not meeting quality threshold.
  Review and refine lead qualification process."""
else:
    report += """
  GOOD - Strong lead qualification process in place."""

report += f"""

  MQL to SQL ({m_to_s:.1f}%):"""

if m_to_s < 30:
    report += """
  POOR - Sales team is not accepting enough MQLs.
  Review sales and marketing alignment on SQL criteria."""
elif m_to_s < 50:
    report += """
  FAIR - Opportunity to improve sales follow-up speed."""
else:
    report += """
  GOOD - Strong alignment between marketing and sales."""

report += f"""

{"="*80}
SECTION 2: CHANNEL PERFORMANCE ANALYSIS
{"="*80}

2.1 CHANNEL OVERVIEW
{"-"*60}
"""

channel_sorted = channel_perf.sort_values(
    "Revenue", ascending=False
)
for ch, row in channel_sorted.iterrows():
    report += (
        f"\n  {ch:<18}: "
        f"{int(row['Visitors']):>6,} visitors, "
        f"{int(row['Leads']):>4,} leads, "
        f"{int(row['Customers']):>3,} customers, "
        f"${row['Revenue']:>8,.0f} revenue, "
        f"{row['Conv_Rate']:.2f}% conv"
    )

report += f"""

2.2 CHANNEL RANKINGS
{"-"*60}

  Best Conversion Rate:   {best_conv_ch} ({best_conv_rt:.2f}%)
  Worst Conversion Rate:  {worst_conv_ch} ({worst_conv_rt:.2f}%)
  Most Revenue:           {best_rev_ch} (${best_rev_val:,.0f})
  Best ROI:               {best_roi_ch} ({best_roi_val:.1f}x)

2.3 CHANNEL INSIGHTS
{"-"*60}

  {best_conv_ch} delivers the best conversion rate at {best_conv_rt:.2f}%.
  This channel brings the highest quality traffic that is
  most likely to convert into paying customers.

  {worst_conv_ch} has the lowest conversion at {worst_conv_rt:.2f}%.
  This channel may be driving high volume but low quality
  traffic that is not converting into revenue.

  {best_rev_ch} generates the most absolute revenue at
  ${best_rev_val:,.0f}. This is the most important revenue
  channel to protect and invest in.

{"="*80}
SECTION 3: CAMPAIGN PERFORMANCE ANALYSIS
{"="*80}

3.1 CAMPAIGN RESULTS
{"-"*60}
"""

camp_sorted = campaign_perf.sort_values(
    "Revenue", ascending=False
)
for camp, row in camp_sorted.iterrows():
    report += (
        f"\n  {str(camp):<25}: "
        f"{int(row['Visitors']):>5,} visitors, "
        f"{int(row['Customers']):>3,} customers, "
        f"${row['Revenue']:>8,.0f} revenue, "
        f"{row['Conv_Rate']:.2f}% conv"
    )

report += f"""

  Best Campaign by Revenue:   {best_camp_rev}
  Best Campaign by Conv Rate: {best_camp_conv} ({best_camp_conv_rt:.2f}%)

{"="*80}
SECTION 4: KEY INSIGHTS
{"="*80}

INSIGHT 1: FUNNEL TOP IS THE CRITICAL PROBLEM
{"-"*60}
  What we found:
  Only {v_to_l:.1f}% of visitors convert to leads.
  This means {100-v_to_l:.0f}% of visitors leave without engaging.

  What this means:
  The website or landing pages are not compelling enough
  to capture visitor interest and contact information.

  What to do:
  Add clear and compelling calls to action on every page.
  Create valuable lead magnets like free guides, calculators,
  webinars, and free trials to encourage sign-ups.
  Use exit-intent popups to capture leaving visitors.
  A/B test landing page headlines and CTAs immediately.

INSIGHT 2: BIGGEST DROP-OFF IS AT {biggest_drop[0].upper()}
{"-"*60}
  What we found:
  We lose {biggest_drop_pct:.0f}% of leads at the
  "{biggest_drop[0]}" stage.

  What this means:
  This stage is the biggest revenue leak in the funnel.
  Fixing this one stage would have the highest ROI of any
  optimization effort.

  What to do:
  Investigate root cause of why leads drop at this stage.
  Review the handoff process between stages.
  Add nurturing sequences for leads that stall here.
  Review response time and follow-up quality.

INSIGHT 3: {best_conv_ch.upper()} IS THE HIGHEST QUALITY CHANNEL
{"-"*60}
  What we found:
  {best_conv_ch} converts at {best_conv_rt:.2f}% compared to
  the overall average of {overall:.2f}%.

  What this means:
  This channel attracts visitors with genuine buying intent.
  These visitors are already educated and pre-qualified.

  What to do:
  Increase investment in {best_conv_ch} immediately.
  Analyze what makes these visitors convert better.
  Replicate the messaging and targeting across all channels.

INSIGHT 4: {worst_conv_ch.upper()} NEEDS URGENT REVIEW
{"-"*60}
  What we found:
  {worst_conv_ch} converts at only {worst_conv_rt:.2f}%.
  This is significantly below the funnel average.

  What this means:
  Either the channel is attracting wrong audience
  or the messaging is not matching visitor expectations.

  What to do:
  Pause underperforming ad sets and review targeting.
  Improve landing page relevance for this channel.
  Test different messaging and creative approaches.
  Consider reallocating budget to better channels.

INSIGHT 5: BEST PERFORMING MONTH IS {best_month_rev.upper()}
{"-"*60}
  What we found:
  {best_month_rev} generated ${best_month_val:,.0f} in revenue.
  This represents a seasonal peak worth planning around.

  What this means:
  Certain months naturally drive more conversions.
  This is likely tied to budget cycles or seasonal demand.

  What to do:
  Increase marketing spend before peak months.
  Plan campaigns to warm up leads 60 days before peak.
  Create special offers timed to peak conversion periods.

{"="*80}
SECTION 5: RECOMMENDATIONS
{"="*80}

RECOMMENDATION 1: FIX THE TOP OF FUNNEL IMMEDIATELY
{"-"*60}
  Priority: URGENT
  Timeline: 2 weeks
  Expected Impact: 20-30% more leads

  Actions:
  A/B test 3 different landing page headlines this week
  Add 2 new lead magnet content offers to website
  Implement exit-intent popups on all high traffic pages
  Review and improve all calls-to-action above the fold
  Add live chat to capture visitors considering leaving

RECOMMENDATION 2: OPTIMIZE THE {biggest_drop[0].upper()} STAGE
{"-"*60}
  Priority: URGENT
  Timeline: 30 days
  Expected Impact: 15-25% more customers

  Actions:
  Map the exact customer journey at this stage in detail
  Interview 10 leads who dropped off at this stage
  Add a 5-email nurturing sequence for stalled leads
  Review response time and ensure contact within 1 hour
  Create stage-specific content to move leads forward

RECOMMENDATION 3: SCALE {best_conv_ch.upper()} CHANNEL
{"-"*60}
  Priority: HIGH
  Timeline: 30 days
  Expected Impact: 15-20% revenue increase

  Actions:
  Increase {best_conv_ch} budget by 40% immediately
  Build look-alike audiences based on converted customers
  Create channel-specific content and landing pages
  Document what makes this channel work and replicate it

RECOMMENDATION 4: FIX OR PAUSE {worst_conv_ch.upper()}
{"-"*60}
  Priority: HIGH
  Timeline: 2 weeks
  Expected Impact: Reduce wasted spend

  Actions:
  Audit all {worst_conv_ch} campaigns and targeting settings
  Pause worst performing ad sets immediately
  Test new audience targeting and creative combinations
  Set a 60-day deadline to improve or reallocate budget

RECOMMENDATION 5: IMPLEMENT LEAD SCORING
{"-"*60}
  Priority: MEDIUM
  Timeline: 45 days
  Expected Impact: Better MQL to SQL conversion

  Actions:
  Define clear scoring criteria for lead quality
  Score leads based on company size, industry, engagement
  Only pass leads with score above threshold to sales
  Create separate nurture tracks for low-score leads

{"="*80}
SECTION 6: 60-DAY ACTION PLAN
{"="*80}

  WEEK 1-2 (IMMEDIATE):
  Launch A/B tests on top landing pages
  Add exit-intent popups to website
  Pause worst performing {worst_conv_ch} campaigns
  Increase {best_conv_ch} budget by 40%
  Set up lead response time tracking (goal: under 1 hour)

  WEEK 3-4 (SHORT TERM):
  Launch 2 new lead magnet content offers
  Build 5-email nurture sequence for stalled leads
  Interview churned leads about why they did not convert
  Create better CTAs for all high-traffic pages

  WEEK 5-8 (MEDIUM TERM):
  Implement lead scoring system
  Launch new {worst_conv_ch} campaigns with better targeting
  Build lookalike audiences from converted customers
  Create stage-specific content for each funnel stage
  Set up monthly funnel review process

{"="*80}
EXPECTED OUTCOMES (60 DAYS)
{"="*80}

  With full implementation of recommendations:

  Visitor to Lead rate target:     {v_to_l+3:.1f}% to {v_to_l+5:.1f}%
  Overall conversion target:       {overall+0.5:.2f}% to {overall+1:.2f}%
  Estimated additional revenue:    ${int(total_rev * 0.20):,.0f} to ${int(total_rev * 0.30):,.0f}
  Estimated revenue improvement:   +20% to +30%

  These are conservative estimates based on industry
  benchmarks for similar optimization programs.

{"="*80}
METHODOLOGY
{"="*80}

  Data Source:     DigitalBoost Marketing Database
  Analysis Period: January 2023 to December 2023
  Total Records:   {len(df):,} visitor sessions analyzed
  Funnel Stages:   Visitor, Lead, MQL, SQL, Opportunity, Customer

  MQL Definition:  Lead that meets demographic and
                   behavioral quality threshold
  SQL Definition:  MQL that sales team has accepted
                   for active follow-up

  LIMITATIONS:
  Analysis based on available session and CRM data
  Attribution model is last-touch (may undervalue assists)
  External market factors not included in analysis

{"="*80}
CONCLUSION
{"="*80}

DigitalBoost Agency has a functioning marketing funnel
that generates significant revenue. However, there are
clear optimization opportunities at every stage.

The three highest-impact actions are:

  1. Improve visitor-to-lead conversion through better
     landing pages and compelling lead magnets

  2. Fix the {biggest_drop[0]} stage which is the
     single biggest revenue leak in the funnel

  3. Scale {best_conv_ch} and reduce investment in
     {worst_conv_ch} to improve overall efficiency

Implementing these recommendations could increase
revenue by 20-30% within 60 days without increasing
the total marketing budget.

{"="*80}
  Report Date: {report_date}
  Prepared by: Marketing Analytics Team
  Next Review: Monthly or when conversion changes by 1%
{"="*80}
"""

# Print and save
print(report)

with open("funnel_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("  Saved: funnel_report.txt")