# ============================================
# MARKETING FUNNEL DASHBOARD
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import warnings
warnings.filterwarnings("ignore")

print("=" * 60)
print("BUILDING MARKETING FUNNEL DASHBOARD")
print("=" * 60)
print()

# Load data
df = pd.read_csv("funnel_clean.csv")
df["visit_date"] = pd.to_datetime(df["visit_date"])

# Colors
navy   = "#1a237e"
blue   = "#2196F3"
green  = "#4CAF50"
orange = "#FF9800"
red    = "#F44336"
purple = "#9C27B0"
teal   = "#009688"
yellow = "#FFC107"

plt.style.use("seaborn-v0_8-whitegrid")

# Prepare data
visitors  = int(df["is_visitor"].sum())
leads     = int(df["is_lead"].sum())
mqls      = int(df["is_mql"].sum())
sqls      = int(df["is_sql"].sum())
opps      = int(df["is_opportunity"].sum())
customers = int(df["is_customer"].sum())

total_revenue = df["deal_value"].sum()
total_cost    = df["visit_cost"].sum()
avg_deal      = (
    df[df["is_customer"] == 1]["deal_value"].mean()
)

funnel_stages  = [
    "Visitors","Leads","MQLs","SQLs","Opps","Customers"
]
funnel_counts  = [
    visitors, leads, mqls, sqls, opps, customers
]
funnel_colors  = [
    blue, teal, green, yellow, orange, red
]

# Channel data
channel_perf = df.groupby("channel").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
)
channel_perf["Conv_Rate"] = (
    channel_perf["Customers"]
    / channel_perf["Visitors"] * 100
)
channel_perf["Lead_Rate"] = (
    channel_perf["Leads"]
    / channel_perf["Visitors"] * 100
)
channel_perf = channel_perf.sort_values(
    "Revenue", ascending=False
)

# Monthly data
month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]
monthly = df.groupby("visit_month_name").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
)
existing_months = [
    m for m in month_order if m in monthly.index
]
monthly = monthly.reindex(existing_months)

# Campaign data
campaign_perf = df.groupby("campaign").agg(
    Visitors  = ("is_visitor",  "sum"),
    Leads     = ("is_lead",     "sum"),
    Customers = ("is_customer", "sum"),
    Revenue   = ("deal_value",  "sum")
)
campaign_perf["Conv_Rate"] = (
    campaign_perf["Customers"]
    / campaign_perf["Visitors"] * 100
)
campaign_perf = campaign_perf.sort_values(
    "Revenue", ascending=False
).head(6)

# Auto-generate colors
num_channels  = len(channel_perf)
num_campaigns = len(campaign_perf)
ch_colors     = plt.cm.Set2(
    np.linspace(0, 1, max(num_channels, 3))
)
camp_colors   = plt.cm.Set3(
    np.linspace(0, 1, max(num_campaigns, 3))
)

# ============================================
# DASHBOARD 1: EXECUTIVE OVERVIEW
# ============================================

print("Building Dashboard 1: Executive Overview...")

fig1 = plt.figure(figsize=(22, 28))
fig1.patch.set_facecolor("#F0F4F8")
gs   = gridspec.GridSpec(
    5, 3, figure=fig1,
    hspace=0.50, wspace=0.35
)

fig1.text(
    0.5, 0.97,
    "DigitalBoost Agency - Marketing Funnel Dashboard",
    fontsize=24, fontweight="bold",
    ha="center", va="top", color=navy
)
fig1.text(
    0.5, 0.955,
    "Full Year 2023  |  Lead Funnel Analysis  |  Confidential",
    fontsize=12, ha="center", va="top", color="gray"
)

# KPI 1: Total Visitors
ax = fig1.add_subplot(gs[0, 0])
ax.set_facecolor(blue)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.text(0.5, 0.65, f"{visitors:,}",
        fontsize=26, fontweight="bold",
        ha="center", va="center", color="white")
ax.text(0.5, 0.25, "Total Visitors",
        fontsize=11, ha="center", va="center",
        color="white")
ax.axis("off")

# KPI 2: Total Leads
ax = fig1.add_subplot(gs[0, 1])
ax.set_facecolor(green)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.text(0.5, 0.65, f"{leads:,}",
        fontsize=26, fontweight="bold",
        ha="center", va="center", color="white")
ax.text(0.5, 0.25, "Total Leads",
        fontsize=11, ha="center", va="center",
        color="white")
ax.axis("off")

# KPI 3: Total Customers
ax = fig1.add_subplot(gs[0, 2])
ax.set_facecolor(orange)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.text(0.5, 0.65, f"{customers:,}",
        fontsize=26, fontweight="bold",
        ha="center", va="center", color="white")
ax.text(0.5, 0.25, "Total Customers",
        fontsize=11, ha="center", va="center",
        color="white")
ax.axis("off")

# KPI 4: Overall Conversion
ax = fig1.add_subplot(gs[1, 0])
ax.set_facecolor(teal)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
conv_rate = customers / visitors * 100
ax.text(0.5, 0.65, f"{conv_rate:.2f}%",
        fontsize=26, fontweight="bold",
        ha="center", va="center", color="white")
ax.text(0.5, 0.25, "Overall Conversion",
        fontsize=10, ha="center", va="center",
        color="white")
ax.axis("off")

# KPI 5: Total Revenue
ax = fig1.add_subplot(gs[1, 1])
ax.set_facecolor(purple)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.text(0.5, 0.65, f"${total_revenue:,.0f}",
        fontsize=22, fontweight="bold",
        ha="center", va="center", color="white")
ax.text(0.5, 0.25, "Total Revenue",
        fontsize=11, ha="center", va="center",
        color="white")
ax.axis("off")

# KPI 6: Avg Deal Value
ax = fig1.add_subplot(gs[1, 2])
ax.set_facecolor(red)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.text(0.5, 0.65, f"${avg_deal:,.0f}",
        fontsize=22, fontweight="bold",
        ha="center", va="center", color="white")
ax.text(0.5, 0.25, "Avg Deal Value",
        fontsize=11, ha="center", va="center",
        color="white")
ax.axis("off")

# Chart 1: Funnel Bar Chart
ax1 = fig1.add_subplot(gs[2, :])
bars = ax1.bar(
    funnel_stages,
    funnel_counts,
    color=funnel_colors,
    alpha=0.85,
    edgecolor="white",
    width=0.6
)
for bar, count, stage in zip(
    bars, funnel_counts, funnel_stages
):
    pct = count / visitors * 100
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 20,
        f"{count:,}\n({pct:.1f}%)",
        ha="center", va="bottom",
        fontsize=10, fontweight="bold"
    )
ax1.set_title(
    "Marketing Funnel - All Stages",
    fontsize=14, fontweight="bold", pad=15
)
ax1.set_ylabel("Number of Records")
ax1.set_facecolor("white")
ax1.yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"{x:,.0f}")
)

# Chart 2: Channel Revenue
ax2 = fig1.add_subplot(gs[3, 0])
ch_rev_colors = plt.cm.Blues(
    np.linspace(0.4, 0.9, len(channel_perf))
)[::-1]
bars = ax2.barh(
    channel_perf.index,
    channel_perf["Revenue"] / 1000,
    color=ch_rev_colors,
    alpha=0.85,
    edgecolor="white",
    height=0.6
)
for bar, val in zip(bars, channel_perf["Revenue"]):
    ax2.text(
        bar.get_width() + 0.5,
        bar.get_y() + bar.get_height() / 2,
        f"${val/1000:.0f}K",
        va="center", fontsize=8, fontweight="bold"
    )
ax2.set_title("Revenue by Channel",
              fontsize=13, fontweight="bold", pad=12)
ax2.set_xlabel("Revenue ($000s)")
ax2.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"${x:.0f}K")
)
ax2.set_facecolor("white")
ax2.invert_yaxis()

# Chart 3: Channel Conversion Rate
ax3 = fig1.add_subplot(gs[3, 1])
ch_sorted = channel_perf.sort_values("Conv_Rate")
conv_colors = plt.cm.RdYlGn(
    np.linspace(0.2, 0.8, len(ch_sorted))
)
bars = ax3.barh(
    ch_sorted.index,
    ch_sorted["Conv_Rate"],
    color=conv_colors,
    alpha=0.85,
    edgecolor="white",
    height=0.6
)
for bar, val in zip(bars, ch_sorted["Conv_Rate"]):
    ax3.text(
        bar.get_width() + 0.05,
        bar.get_y() + bar.get_height() / 2,
        f"{val:.2f}%",
        va="center", fontsize=8, fontweight="bold"
    )
ax3.set_title("Conversion Rate by Channel",
              fontsize=13, fontweight="bold", pad=12)
ax3.set_xlabel("Conversion Rate (%)")
ax3.set_facecolor("white")

# Chart 4: Monthly Leads and Customers
ax4 = fig1.add_subplot(gs[3, 2])
x       = range(len(monthly))
x_ticks = [m[:3] for m in monthly.index]

ax4.plot(x, monthly["Leads"],
         color=blue, linewidth=2,
         marker="o", markersize=4,
         label="Leads")
ax4.plot(x, monthly["Customers"],
         color=orange, linewidth=2,
         marker="s", markersize=4,
         label="Customers")
ax4.set_xticks(x)
ax4.set_xticklabels(x_ticks, rotation=45, fontsize=7)
ax4.set_title("Monthly Leads vs Customers",
              fontsize=13, fontweight="bold", pad=12)
ax4.set_ylabel("Count")
ax4.legend(fontsize=8)
ax4.set_facecolor("white")

# Chart 5: Conversion Rates Between Stages
ax5 = fig1.add_subplot(gs[4, :])
stage_labels = [
    "V→Lead", "Lead→MQL", "MQL→SQL",
    "SQL→Opp", "Opp→Cust"
]
stage_rates = [
    leads / visitors * 100,
    mqls / leads * 100 if leads > 0 else 0,
    sqls / mqls * 100 if mqls > 0 else 0,
    opps / sqls * 100 if sqls > 0 else 0,
    customers / opps * 100 if opps > 0 else 0
]
stage_col = [
    green if r > 50 else orange if r > 25 else red
    for r in stage_rates
]
bars = ax5.bar(
    stage_labels,
    stage_rates,
    color=stage_col,
    alpha=0.85,
    edgecolor="white",
    width=0.6
)
for bar, val in zip(bars, stage_rates):
    ax5.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{val:.1f}%",
        ha="center", va="bottom",
        fontsize=11, fontweight="bold"
    )
ax5.set_title(
    "Stage-by-Stage Conversion Rates",
    fontsize=14, fontweight="bold", pad=15
)
ax5.set_ylabel("Conversion Rate (%)")
ax5.set_facecolor("white")
ax5.axhline(
    y=50, color=navy,
    linestyle="--", alpha=0.4,
    label="50% benchmark"
)
ax5.legend(fontsize=9)

fig1.text(
    0.5, 0.01,
    "DigitalBoost Agency | Marketing Analytics | Confidential | 2024",
    fontsize=9, ha="center", va="bottom", color="gray"
)

plt.savefig(
    "dashboard_overview.png",
    dpi=150,
    bbox_inches="tight",
    facecolor=fig1.get_facecolor()
)
print("  Saved: dashboard_overview.png")
plt.close(fig1)

# ============================================
# DASHBOARD 2: CHANNEL AND CAMPAIGN
# ============================================

print("Building Dashboard 2: Channel and Campaign...")

fig2, axes = plt.subplots(2, 2, figsize=(18, 14))
fig2.patch.set_facecolor("#F0F4F8")
fig2.suptitle(
    "DigitalBoost Agency - Channel and Campaign Analysis",
    fontsize=18, fontweight="bold",
    color=navy, y=1.02
)

# Chart 1: Monthly revenue trend
ax = axes[0, 0]
ax.bar(
    range(len(monthly)),
    monthly["Revenue"] / 1000,
    color=blue, alpha=0.7,
    edgecolor="white"
)
ax.plot(
    range(len(monthly)),
    monthly["Revenue"] / 1000,
    color=navy, linewidth=2,
    marker="o", markersize=5
)
ax.set_xticks(range(len(monthly)))
ax.set_xticklabels(
    [m[:3] for m in monthly.index],
    rotation=45, fontsize=8
)
ax.set_title("Monthly Revenue Trend",
             fontsize=13, fontweight="bold")
ax.set_ylabel("Revenue ($000s)")
ax.yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"${x:.0f}K")
)
ax.set_facecolor("white")

# Chart 2: Channel lead rate comparison
ax = axes[0, 1]
ch_lead = channel_perf.sort_values("Lead_Rate")
lead_colors = plt.cm.Greens(
    np.linspace(0.3, 0.9, len(ch_lead))
)
bars = ax.barh(
    ch_lead.index,
    ch_lead["Lead_Rate"],
    color=lead_colors,
    alpha=0.85,
    edgecolor="white",
    height=0.6
)
for bar, val in zip(bars, ch_lead["Lead_Rate"]):
    ax.text(
        bar.get_width() + 0.1,
        bar.get_y() + bar.get_height() / 2,
        f"{val:.1f}%",
        va="center", fontsize=9
    )
ax.set_title("Lead Rate by Channel",
             fontsize=13, fontweight="bold")
ax.set_xlabel("Visitor to Lead Rate (%)")
ax.set_facecolor("white")

# Chart 3: Campaign performance
ax = axes[1, 0]
camp_rev_colors = plt.cm.Oranges(
    np.linspace(0.4, 0.9, len(campaign_perf))
)[::-1]
bars = ax.barh(
    campaign_perf.index,
    campaign_perf["Revenue"] / 1000,
    color=camp_rev_colors,
    alpha=0.85,
    edgecolor="white",
    height=0.6
)
for bar, val in zip(bars, campaign_perf["Revenue"]):
    ax.text(
        bar.get_width() + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"${val/1000:.0f}K",
        va="center", fontsize=9, fontweight="bold"
    )
ax.set_title("Revenue by Campaign (Top 6)",
             fontsize=13, fontweight="bold")
ax.set_xlabel("Revenue ($000s)")
ax.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"${x:.0f}K")
)
ax.set_facecolor("white")
ax.invert_yaxis()

# Chart 4: Funnel drop-off visualization
ax = axes[1, 1]
drop_stages = [
    "Visitor","Lead","MQL","SQL","Opp","Customer"
]
drop_counts = [
    visitors, leads, mqls, sqls, opps, customers
]
drop_colors = [
    "#1565C0","#1976D2","#42A5F5",
    "#66BB6A","#FFA726","#EF5350"
]
bars = ax.bar(
    drop_stages,
    drop_counts,
    color=drop_colors,
    alpha=0.85,
    edgecolor="white",
    width=0.7
)
for bar, count in zip(bars, drop_counts):
    pct = count / visitors * 100
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 10,
        f"{pct:.0f}%",
        ha="center", va="bottom",
        fontsize=9, fontweight="bold"
    )
ax.set_title("Funnel Drop-Off (% of Visitors)",
             fontsize=13, fontweight="bold")
ax.set_ylabel("Count")
ax.yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"{x:,.0f}")
)
ax.set_facecolor("white")

plt.tight_layout()
plt.savefig(
    "dashboard_channels.png",
    dpi=150,
    bbox_inches="tight",
    facecolor=fig2.get_facecolor()
)
print("  Saved: dashboard_channels.png")
plt.close(fig2)

print()
print("=" * 60)
print("Both dashboards created successfully!")
print("=" * 60)