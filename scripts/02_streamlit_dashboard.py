import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    page_icon="🍫",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# LOAD DATA
# ============================================================

product_df = pd.read_csv(
    "data/processed/product_profitability_analysis.csv"
)

division_df = pd.read_csv(
    "data/processed/division_profitability_analysis.csv"
)

monthly_df = pd.read_csv(
    "data/processed/monthly_margin_analysis.csv"
)

pareto_df = pd.read_csv(
    "data/processed/pareto_analysis.csv"
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🍫 Nassau Candy")

    st.markdown(
        """
        ### Profitability Analysis

        Interactive analysis of product profitability,
        gross margins, portfolio performance and
        recommended business actions.
        """
    )

    st.divider()

    st.subheader("Product Filters")

    category_options = ["All"] + sorted(
        product_df["Portfolio_Category"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_category = st.selectbox(
        "Portfolio Category",
        category_options
    )

    risk_options = ["All"] + sorted(
        product_df["Risk_Severity"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_risk = st.selectbox(
        "Risk Severity",
        risk_options
    )

    st.divider()

    st.caption(
        "Use the filters to explore product-level "
        "profitability and risk."
    )


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_product_df = product_df.copy()

if selected_category != "All":
    filtered_product_df = filtered_product_df[
        filtered_product_df["Portfolio_Category"]
        == selected_category
    ]

if selected_risk != "All":
    filtered_product_df = filtered_product_df[
        filtered_product_df["Risk_Severity"]
        == selected_risk
    ]


# ============================================================
# HEADER
# ============================================================

st.title("🍫 Nassau Candy Profitability Dashboard")

st.markdown(
    "**Product Line Profitability & Margin Performance Analysis**"
)

st.caption(
    "Interactive business intelligence dashboard for "
    "revenue, profitability, margin and portfolio analysis."
)


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_revenue = product_df["Total_Sales"].sum()

total_gross_profit = product_df["Total_Gross_Profit"].sum()

overall_gross_margin = (
    total_gross_profit / total_revenue
) * 100

products_analyzed = product_df["Product Name"].nunique()

top_profit_product = product_df.loc[
    product_df["Total_Gross_Profit"].idxmax(),
    "Product Name"
]


# ============================================================
# KPI CARDS
# ============================================================

st.subheader("Executive KPIs")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Total Revenue",
        f"${total_revenue:,.2f}"
    )

with col2:
    st.metric(
        "Gross Profit",
        f"${total_gross_profit:,.2f}"
    )

with col3:
    st.metric(
        "Gross Margin",
        f"{overall_gross_margin:.2f}%"
    )

with col4:
    st.metric(
        "Products Analyzed",
        products_analyzed
    )

with col5:
    st.metric(
        "Top Profit Product",
        top_profit_product
    )


st.divider()


# ============================================================
# FILTER STATUS
# ============================================================

st.subheader("Product Analysis")

st.caption(
    f"Showing {len(filtered_product_df)} of "
    f"{len(product_df)} products"
)


if filtered_product_df.empty:

    st.warning(
        "No products match the selected filters. "
        "Try changing one of the filters."
    )

else:

    # ========================================================
    # PRODUCT TABLE
    # ========================================================

    st.dataframe(
        filtered_product_df,
        column_config={

            "Product Name": st.column_config.TextColumn(
                "Product"
            ),

            "Total_Sales": st.column_config.NumberColumn(
                "Total Sales",
                format="$%.2f"
            ),

            "Total_Units": st.column_config.NumberColumn(
                "Total Units",
                format="%d"
            ),

            "Total_Cost": st.column_config.NumberColumn(
                "Total Cost",
                format="$%.2f"
            ),

            "Total_Gross_Profit": st.column_config.NumberColumn(
                "Gross Profit",
                format="$%.2f"
            ),

            "Gross_Margin_%": st.column_config.NumberColumn(
                "Gross Margin",
                format="%.2f%%"
            ),

            "Profit_Per_Unit": st.column_config.NumberColumn(
                "Profit / Unit",
                format="$%.2f"
            ),

            "Revenue_Contribution_%": st.column_config.NumberColumn(
                "Revenue Contribution",
                format="%.2f%%"
            ),

            "Profit_Contribution_%": st.column_config.NumberColumn(
                "Profit Contribution",
                format="%.2f%%"
            ),

            "Cost_Ratio_%": st.column_config.NumberColumn(
                "Cost Ratio",
                format="%.2f%%"
            ),

            "Sales_Cost_Ratio": st.column_config.NumberColumn(
                "Sales / Cost Ratio",
                format="%.2f"
            ),

            "Portfolio_Category": st.column_config.TextColumn(
                "Portfolio Category"
            ),

            "Recommended_Action": st.column_config.TextColumn(
                "Recommended Action"
            ),

            "Risk_Severity": st.column_config.TextColumn(
                "Risk Severity"
            )
        },
        use_container_width=True,
        hide_index=True,
        height=450
    )


# ============================================================
# GROSS PROFIT BY PRODUCT
# ============================================================

st.subheader("Gross Profit by Product")

profit_chart = filtered_product_df[
    ["Product Name", "Total_Gross_Profit"]
].sort_values(
    "Total_Gross_Profit",
    ascending=True
)

profit_fig = px.bar(
    profit_chart,
    x="Total_Gross_Profit",
    y="Product Name",
    orientation="h",
    title="Gross Profit by Product",
    labels={
        "Total_Gross_Profit": "Gross Profit ($)",
        "Product Name": "Product"
    }
)

profit_fig.update_layout(
    height=600,
    showlegend=False
)

st.plotly_chart(
    profit_fig,
    use_container_width=True
)


st.divider()


# ============================================================
# DIVISION PERFORMANCE
# ============================================================

st.subheader("Division Performance")

division_col1, division_col2 = st.columns(2)


with division_col1:

    revenue_fig = px.bar(
        division_df,
        x="Division",
        y="Total_Sales",
        title="Revenue by Division",
        labels={
            "Total_Sales": "Revenue ($)",
            "Division": "Division"
        }
    )

    revenue_fig.update_layout(
        showlegend=False
    )

    st.plotly_chart(
        revenue_fig,
        use_container_width=True
    )


with division_col2:

    division_profit_fig = px.bar(
        division_df,
        x="Division",
        y="Total_Gross_Profit",
        title="Gross Profit by Division",
        labels={
            "Total_Gross_Profit": "Gross Profit ($)",
            "Division": "Division"
        }
    )

    division_profit_fig.update_layout(
        showlegend=False
    )

    st.plotly_chart(
        division_profit_fig,
        use_container_width=True
    )


# ============================================================
# GROSS MARGIN BY DIVISION
# ============================================================

st.subheader("Gross Margin by Division")

margin_fig = px.bar(
    division_df,
    x="Division",
    y="Gross_Margin_%",
    title="Gross Margin by Division",
    labels={
        "Gross_Margin_%": "Gross Margin (%)",
        "Division": "Division"
    }
)

margin_fig.update_layout(
    showlegend=False
)

st.plotly_chart(
    margin_fig,
    use_container_width=True
)


# ============================================================
# MONTHLY MARGIN TREND
# ============================================================

st.subheader("Monthly Gross Margin Trend")

monthly_fig = px.line(
    monthly_df,
    x="Order_Month",
    y="Gross_Margin_%",
    markers=True,
    title="Monthly Gross Margin Trend",
    labels={
        "Order_Month": "Order Month",
        "Gross_Margin_%": "Gross Margin (%)"
    }
)

monthly_fig.update_layout(
    height=500
)

st.plotly_chart(
    monthly_fig,
    use_container_width=True
)


st.divider()


# ============================================================
# PRODUCT PORTFOLIO SEGMENTATION
# ============================================================

st.subheader("Product Portfolio Segmentation")

portfolio_fig = px.scatter(
    filtered_product_df,
    x="Total_Sales",
    y="Gross_Margin_%",
    size="Total_Gross_Profit",
    hover_name="Product Name",
    hover_data={
        "Total_Sales": ":,.2f",
        "Gross_Margin_%": ":.2f",
        "Total_Gross_Profit": ":,.2f",
        "Portfolio_Category": True
    },
    title="Sales vs Gross Margin by Product",
    labels={
        "Total_Sales": "Total Sales ($)",
        "Gross_Margin_%": "Gross Margin (%)"
    }
)

portfolio_fig.update_layout(
    height=600
)

st.plotly_chart(
    portfolio_fig,
    use_container_width=True
)


# ============================================================
# PROFIT PARETO
# ============================================================

st.subheader("Profit Concentration by Product")

pareto_plot = pareto_df.sort_values(
    "Total_Gross_Profit",
    ascending=False
).copy()

pareto_fig = go.Figure()


# Gross profit bars

pareto_fig.add_trace(
    go.Bar(
        x=pareto_plot["Product Name"],
        y=pareto_plot["Total_Gross_Profit"],
        name="Gross Profit",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Gross Profit: $%{y:,.2f}"
            "<extra></extra>"
        )
    )
)


# Cumulative profit line

pareto_fig.add_trace(
    go.Scatter(
        x=pareto_plot["Product Name"],
        y=pareto_plot["Cumulative_Profit_%"],
        name="Cumulative Profit %",
        mode="lines+markers",
        yaxis="y2",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Cumulative Profit: %{y:.2f}%"
            "<extra></extra>"
        )
    )
)


# 80% threshold

pareto_fig.add_hline(
    y=80,
    yref="y2",
    line_dash="dash",
    annotation_text="80% Profit Threshold",
    annotation_position="top right"
)


pareto_fig.update_layout(

    title="Profit Pareto Analysis",

    xaxis_title="Product",

    yaxis=dict(
        title="Gross Profit ($)"
    ),

    yaxis2=dict(
        title="Cumulative Profit (%)",
        overlaying="y",
        side="right",
        range=[0, 110]
    ),

    xaxis_tickangle=-45,

    height=650,

    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    )
)

st.plotly_chart(
    pareto_fig,
    use_container_width=True
)


# ============================================================
# RISK & RECOMMENDED ACTION
# ============================================================

st.subheader("Product Risk & Recommended Action")

risk_df = filtered_product_df[
    [
        "Product Name",
        "Gross_Margin_%",
        "Total_Gross_Profit",
        "Risk_Severity",
        "Recommended_Action"
    ]
].sort_values(
    "Total_Gross_Profit",
    ascending=False
)


if risk_df.empty:

    st.info(
        "No products available for the selected filters."
    )

else:

    st.dataframe(
        risk_df,
        column_config={

            "Product Name": st.column_config.TextColumn(
                "Product"
            ),

            "Gross_Margin_%": st.column_config.NumberColumn(
                "Gross Margin",
                format="%.2f%%"
            ),

            "Total_Gross_Profit": st.column_config.NumberColumn(
                "Gross Profit",
                format="$%.2f"
            ),

            "Risk_Severity": st.column_config.TextColumn(
                "Risk Severity"
            ),

            "Recommended_Action": st.column_config.TextColumn(
                "Recommended Action"
            )
        },
        use_container_width=True,
        hide_index=True,
        height=450
    )


# ============================================================
# EXECUTIVE INSIGHTS
# ============================================================

st.divider()

st.subheader("Executive Insights")

insight_col1, insight_col2, insight_col3 = st.columns(3)


with insight_col1:

    st.markdown("### 🏆 Profit Concentration")

    st.write(
        "The five Wonka Bar products are the core "
        "profit drivers and account for the majority "
        "of total gross profit."
    )


with insight_col2:

    st.markdown("### 📊 Margin Stability")

    st.write(
        "Monthly gross margins remain relatively "
        "stable around the mid-60% range, indicating "
        "limited overall margin volatility."
    )


with insight_col3:

    st.markdown("### ⚠️ Margin Risk")

    st.write(
        "Kazookles has a particularly low gross margin "
        "and requires pricing or cost review despite "
        "generating meaningful sales."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Nassau Candy Profitability Analysis • "
    "Revenue | Profitability | Margin | Portfolio Risk"
)