
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Restaurant Profitability Dashboard",
    page_icon="🍽️",
    layout="wide"
)

sns.set_theme(style="whitegrid")

# ==================================================
# 2. LOAD DATA
# ==================================================

@st.cache_data
def load_data():
    return pd.read_csv("data/restaurant_final.csv")


try:
    df = load_data()
except Exception as error:
    st.error(f"Could not load dataset: {error}")
    st.stop()


required_columns = [
    "RestaurantID", "RestaurantName", "Segment", "CuisineType",
    "Subregion", "TotalRevenue", "TotalNetProfit", "ProfitMargin",
    "InStoreRevenue", "UberEatsRevenue", "DoorDashRevenue",
    "SelfDeliveryRevenue", "InStoreNetProfit", "UberEatsNetProfit",
    "DoorDashNetProfit", "SelfDeliveryNetProfit",
    "COGSRate", "OPEXRate", "CommissionRate",
    "DeliveryCostPerOrder", "SD_DeliveryTotalCost"
]

missing_columns = [c for c in required_columns if c not in df.columns]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()


# ==================================================
# 3. CHANNEL DEFINITIONS
# ==================================================

CHANNELS = {
    "In-store": {
        "revenue": "InStoreRevenue",
        "profit": "InStoreNetProfit"
    },
    "Uber Eats": {
        "revenue": "UberEatsRevenue",
        "profit": "UberEatsNetProfit"
    },
    "DoorDash": {
        "revenue": "DoorDashRevenue",
        "profit": "DoorDashNetProfit"
    },
    "Self-delivery": {
        "revenue": "SelfDeliveryRevenue",
        "profit": "SelfDeliveryNetProfit"
    }
}


def channel_summary(data):
    rows = []

    for channel, columns in CHANNELS.items():
        revenue = data[columns["revenue"]].sum()
        profit = data[columns["profit"]].sum()

        margin = profit / revenue * 100 if revenue else 0

        rows.append({
            "Channel": channel,
            "Revenue": revenue,
            "Net Profit": profit,
            "Profit Margin (%)": margin
        })

    return pd.DataFrame(rows)


def currency(value):
    return f"NZ${value:,.2f}"


def draw_bar_chart(data, x, y, title, ylabel):
    fig, ax = plt.subplots(figsize=(10, 4.5))

    sns.barplot(data=data, x=x, y=y, ax=ax)

    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel("")
    ax.set_ylabel(ylabel)
    ax.tick_params(axis="x", rotation=20)

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def draw_waterfall(revenue, profit, title):
    # The difference is a residual representing all costs
    # and other adjustments between revenue and net profit.
    residual = profit - revenue

    fig, ax = plt.subplots(figsize=(8, 4.5))

    # Revenue bar
    ax.bar(0, revenue, width=0.55)

    # Cost and other adjustment bridge
    bottom = min(revenue, profit)
    ax.bar(
        1,
        abs(residual),
        bottom=bottom,
        width=0.55
    )

    # Net profit total bar
    ax.bar(2, profit, width=0.55)

    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels([
        "Revenue",
        "Costs & other\nadjustments",
        "Net Profit"
    ])

    ax.set_ylabel("NZD")
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.axhline(0, linewidth=0.8)

    for x, value in enumerate([revenue, residual, profit]):
        if x == 1:
            label_y = bottom + abs(residual) / 2
        else:
            label_y = value

        ax.annotate(
            f"{value:,.0f}",
            (x, label_y),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            fontsize=9
        )

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


# ==================================================
# 4. DASHBOARD HEADER
# ==================================================

st.title("🍽️ Restaurant Profitability Dashboard")

st.markdown("""
### Cost Structure and Channel-Wise Profitability Analysis

An interactive business analysis of restaurant revenue,
profitability, cost structure and sales channel performance.
""")

st.divider()


# ==================================================
# 5. SIDEBAR FILTERS
# ==================================================

st.sidebar.title("Dashboard Controls")

st.sidebar.subheader("Restaurant Filters")

segments = sorted(df["Segment"].dropna().unique())
cuisines = sorted(df["CuisineType"].dropna().unique())
regions = sorted(df["Subregion"].dropna().unique())

selected_segments = st.sidebar.multiselect(
    "Restaurant Segment",
    segments,
    default=segments
)

selected_cuisines = st.sidebar.multiselect(
    "Cuisine Type",
    cuisines,
    default=cuisines
)

selected_regions = st.sidebar.multiselect(
    "Region",
    regions,
    default=regions
)

st.sidebar.divider()
st.sidebar.subheader("Sales Channel")

selected_channel = st.sidebar.selectbox(
    "Select Channel",
    ["All Channels"] + list(CHANNELS.keys())
)

filtered_df = df[
    df["Segment"].isin(selected_segments)
    & df["CuisineType"].isin(selected_cuisines)
    & df["Subregion"].isin(selected_regions)
].copy()

if filtered_df.empty:
    st.warning("No restaurants match your selected filters.")
    st.stop()


# ==================================================
# 6. BUSINESS OVERVIEW
# ==================================================

st.header("1. Business Overview")

restaurant_count = len(filtered_df)
total_revenue = filtered_df["TotalRevenue"].sum()
total_profit = filtered_df["TotalNetProfit"].sum()

overall_margin = (
    total_profit / total_revenue * 100
    if total_revenue else 0
)

loss_count = (filtered_df["TotalNetProfit"] < 0).sum()

loss_percentage = (
    loss_count / restaurant_count * 100
    if restaurant_count else 0
)

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Restaurants", f"{restaurant_count:,}")
k2.metric("Total Revenue", currency(total_revenue))
k3.metric("Total Net Profit", currency(total_profit))
k4.metric("Profit Margin", f"{overall_margin:.2f}%")
k5.metric(
    "Loss-Making Restaurants",
    f"{loss_count:,}",
    delta=f"{loss_percentage:.2f}% of selected",
    delta_color="inverse"
)

st.divider()


# ==================================================
# 7. CHANNEL-WISE PROFIT COMPARISON
# ==================================================

st.header("2. Channel-Wise Profit Comparison")

channel_data = channel_summary(filtered_df)

if selected_channel == "All Channels":
    chart_data = channel_data.copy()
else:
    chart_data = channel_data[
        channel_data["Channel"] == selected_channel
    ].copy()

left, right = st.columns(2)

with left:
    draw_bar_chart(
        chart_data,
        "Channel",
        "Revenue",
        "Revenue by Sales Channel",
        "Revenue (NZD)"
    )

with right:
    draw_bar_chart(
        chart_data,
        "Channel",
        "Net Profit",
        "Net Profit by Sales Channel",
        "Net Profit (NZD)"
    )

st.subheader("Channel Profit Margin")

draw_bar_chart(
    chart_data,
    "Channel",
    "Profit Margin (%)",
    "Profit Margin by Sales Channel",
    "Profit Margin (%)"
)

st.dataframe(
    chart_data.round(2),
    use_container_width=True,
    hide_index=True
)

st.divider()


# ==================================================
# 8. MARGIN WATERFALL
# ==================================================

st.header("3. Profit Margin Waterfall Analysis")

st.markdown("""
The waterfall shows how revenue connects to net profit.
The middle bar is the residual difference between revenue and
net profit. It represents all costs and other adjustments together;
it is not a separately verified breakdown of individual costs.
""")

if selected_channel == "All Channels":
    waterfall_channel = st.selectbox(
        "Choose a channel for the waterfall",
        list(CHANNELS.keys())
    )
else:
    waterfall_channel = selected_channel

waterfall_columns = CHANNELS[waterfall_channel]

waterfall_revenue = filtered_df[
    waterfall_columns["revenue"]
].sum()

waterfall_profit = filtered_df[
    waterfall_columns["profit"]
].sum()

waterfall_margin = (
    waterfall_profit / waterfall_revenue * 100
    if waterfall_revenue else 0
)

w1, w2, w3 = st.columns(3)

w1.metric("Channel Revenue", currency(waterfall_revenue))
w2.metric("Channel Net Profit", currency(waterfall_profit))
w3.metric("Channel Profit Margin", f"{waterfall_margin:.2f}%")

draw_waterfall(
    waterfall_revenue,
    waterfall_profit,
    f"{waterfall_channel}: Revenue to Net Profit"
)

st.divider()


# ==================================================
# 9. COST COMPONENT BREAKDOWN
# ==================================================

st.header("4. Cost Component Breakdown")

cost1, cost2, cost3, cost4 = st.columns(4)

cost1.metric(
    "Average COGS Rate",
    f"{filtered_df['COGSRate'].mean() * 100:.2f}%"
)

cost2.metric(
    "Average OPEX Rate",
    f"{filtered_df['OPEXRate'].mean() * 100:.2f}%"
)

cost3.metric(
    "Average Commission Rate",
    f"{filtered_df['CommissionRate'].mean() * 100:.2f}%"
)

cost4.metric(
    "Average Delivery Cost / Order",
    currency(filtered_df["DeliveryCostPerOrder"].mean())
)

cost_data = pd.DataFrame({
    "Cost Component": ["COGS", "OPEX", "Commission"],
    "Average Rate (%)": [
        filtered_df["COGSRate"].mean() * 100,
        filtered_df["OPEXRate"].mean() * 100,
        filtered_df["CommissionRate"].mean() * 100
    ]
})

left, right = st.columns(2)

with left:
    draw_bar_chart(
        cost_data,
        "Cost Component",
        "Average Rate (%)",
        "Average Cost Component Rates",
        "Average Rate (%)"
    )

with right:
    st.metric(
        "Total Self-delivery Cost",
        currency(filtered_df["SD_DeliveryTotalCost"].sum())
    )

    st.metric(
        "Average Self-delivery Cost per Restaurant",
        currency(filtered_df["SD_DeliveryTotalCost"].mean())
    )

st.caption(
    "Cost rates are shown as dataset averages. Their calculation "
    "bases may differ, so do not add these percentages together."
)

st.divider()


# ==================================================
# 10. CUISINE PROFITABILITY HEATMAP
# ==================================================

st.header("5. Cuisine and Segment Profitability Heatmaps")

st.subheader("Cuisine-wise Channel Profit Margin")

cuisine_heatmap = {}

for channel, columns in CHANNELS.items():
    grouped = filtered_df.groupby("CuisineType")

    revenue = grouped[columns["revenue"]].sum()
    profit = grouped[columns["profit"]].sum()

    cuisine_heatmap[channel] = (
        profit / revenue.replace(0, np.nan) * 100
    )

cuisine_heatmap_df = pd.DataFrame(cuisine_heatmap)

fig, ax = plt.subplots(figsize=(11, 6))

sns.heatmap(
    cuisine_heatmap_df,
    annot=True,
    fmt=".1f",
    cmap="RdYlGn",
    center=0,
    linewidths=0.5,
    ax=ax
)

ax.set_title("Cuisine-wise Channel Profit Margin (%)")
ax.set_xlabel("Sales Channel")
ax.set_ylabel("Cuisine Type")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)


# ==================================================
# 11. SEGMENT PROFITABILITY HEATMAP
# ==================================================

st.subheader("Segment-wise Channel Profit Margin")

segment_heatmap = {}

for channel, columns in CHANNELS.items():
    grouped = filtered_df.groupby("Segment")

    revenue = grouped[columns["revenue"]].sum()
    profit = grouped[columns["profit"]].sum()

    segment_heatmap[channel] = (
        profit / revenue.replace(0, np.nan) * 100
    )

segment_heatmap_df = pd.DataFrame(segment_heatmap)

fig, ax = plt.subplots(figsize=(10, 5))

sns.heatmap(
    segment_heatmap_df,
    annot=True,
    fmt=".1f",
    cmap="RdYlGn",
    center=0,
    linewidths=0.5,
    ax=ax
)

ax.set_title("Segment-wise Channel Profit Margin (%)")
ax.set_xlabel("Sales Channel")
ax.set_ylabel("Restaurant Segment")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.caption(
    "Heatmap margins are calculated as total channel net profit "
    "divided by total channel revenue within each group."
)

st.divider()


# ==================================================
# 12. COMMISSION WHAT-IF ANALYSIS
# ==================================================

st.header("6. What-If Analysis")

st.subheader("Platform Commission Reduction")

st.markdown("""
Estimate the effect of reducing commission on Uber Eats and DoorDash.
The calculation assumes commission savings flow directly into
channel net profit, with all other factors unchanged.
""")

commission_reduction = st.slider(
    "Commission reduction (percentage points)",
    min_value=0,
    max_value=15,
    value=5,
    step=1
)

uber_savings = (
    filtered_df["UberEatsRevenue"].sum()
    * commission_reduction / 100
)

doordash_savings = (
    filtered_df["DoorDashRevenue"].sum()
    * commission_reduction / 100
)

uber_adjusted_profit = (
    filtered_df["UberEatsNetProfit"].sum() + uber_savings
)

doordash_adjusted_profit = (
    filtered_df["DoorDashNetProfit"].sum() + doordash_savings
)

a, b = st.columns(2)

a.metric(
    "Uber Eats Adjusted Profit",
    currency(uber_adjusted_profit),
    delta=f"+{currency(uber_savings)}"
)

b.metric(
    "DoorDash Adjusted Profit",
    currency(doordash_adjusted_profit),
    delta=f"+{currency(doordash_savings)}"
)

st.divider()


# ==================================================
# 13. DELIVERY COST WHAT-IF ANALYSIS
# ==================================================

st.subheader("Self-delivery Cost Reduction")

delivery_reduction = st.slider(
    "Self-delivery cost reduction (%)",
    min_value=0,
    max_value=50,
    value=10,
    step=5
)

current_delivery_cost = filtered_df["SD_DeliveryTotalCost"].sum()

estimated_delivery_savings = (
    current_delivery_cost * delivery_reduction / 100
)

adjusted_delivery_profit = (
    filtered_df["SelfDeliveryNetProfit"].sum()
    + estimated_delivery_savings
)

a, b = st.columns(2)

a.metric(
    "Estimated Delivery Cost Savings",
    currency(estimated_delivery_savings)
)

b.metric(
    "Adjusted Self-delivery Net Profit",
    currency(adjusted_delivery_profit)
)

st.caption(
    "This is a simplified scenario, not a forecast. It assumes "
    "the cost saving is achievable and flows directly into profit."
)

st.divider()


# ==================================================
# 14. PROJECT NOTES
# ==================================================

with st.expander("Project Methodology and Limitations"):
    st.markdown("""
    - The dashboard uses the prepared restaurant dataset.
    - Channel profit margins use total channel net profit divided
      by total channel revenue.
    - Heatmap margins are weighted by group revenue.
    - The waterfall's middle bar is a residual, not a verified
      itemized cost breakdown.
    - Cost rates are displayed separately because their bases
      may differ.
    - What-if scenarios are simplified assumptions, not forecasts.
    - The dataset is a point-in-time snapshot, not a time series.
    """)


# ==================================================
# 15. DOWNLOAD FILTERED DATA
# ==================================================

st.header("📥 Download Filtered Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Restaurant Dataset",
    data=csv_data,
    file_name="restaurant_profitability_filtered.csv",
    mime="text/csv"
)

st.success(
    "Restaurant Profitability Dashboard loaded successfully!"
)
