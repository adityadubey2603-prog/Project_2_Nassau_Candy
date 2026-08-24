import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/Nassau Candy Distributor.csv")
# Display basic information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
# Financial Data Validation

# Check whether Gross Profit = Sales - Cost
df["Calculated Gross Profit"] = df["Sales"] - df["Cost"]

profit_difference = (
    df["Gross Profit"] - df["Calculated Gross Profit"]
).abs()

print("\nGross Profit Validation:")
print("Maximum difference:", profit_difference.max())
print("Records with mismatch:", (profit_difference > 0.01).sum())

# Check for zero or negative sales
print("\nSales Validation:")
print("Zero sales:", (df["Sales"] == 0).sum())
print("Negative sales:", (df["Sales"] < 0).sum())

# Check for zero or negative units
print("\nUnits Validation:")
print("Zero units:", (df["Units"] == 0).sum())
print("Negative units:", (df["Units"] < 0).sum())

# Check for negative cost
print("\nCost Validation:")
print("Negative cost:", (df["Cost"] < 0).sum())
print("Zero cost:", (df["Cost"] == 0).sum())
# Date Validation

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%d-%m-%Y"
)

print("\nDate Data Types:")
print(df[["Order Date", "Ship Date"]].dtypes)

print("\nOrder Date Range:")
print(df["Order Date"].min(), "to", df["Order Date"].max())

print("\nShip Date Range:")
print(df["Ship Date"].min(), "to", df["Ship Date"].max())
# Calculate shipping duration
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("\nShipping Days:")
print(df["Shipping Days"].describe())

print("\nNegative Shipping Days:")
print((df["Shipping Days"] < 0).sum())
# Categorical Data Inspection

print("\nDivision Values:")
print(df["Division"].value_counts())

print("\nRegion Values:")
print(df["Region"].value_counts())

print("\nShip Mode Values:")
print(df["Ship Mode"].value_counts())

print("\nUnique Products:")
print(df["Product Name"].nunique())
print("\nProduct List:")
print(df["Product Name"].unique())
# Gross Margin Calculation

df["Gross Margin (%)"] = (
    df["Gross Profit"] / df["Sales"]
) * 100

print("\nGross Margin Statistics:")
print(df["Gross Margin (%)"].describe())
# Product-Level Profitability Analysis

product_analysis = (
    df.groupby("Product Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Units=("Units", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

# Calculate product-level gross margin
product_analysis["Gross_Margin_%"] = (
    product_analysis["Total_Gross_Profit"]
    / product_analysis["Total_Sales"]
) * 100

print("\nProduct-Level Profitability:")
print(product_analysis)
# Calculate profit per unit
product_analysis["Profit_Per_Unit"] = (
    product_analysis["Total_Gross_Profit"]
    / product_analysis["Total_Units"]
)

print("\nProduct Profitability with Profit per Unit:")
print(
    product_analysis[
        [
            "Product Name",
            "Total_Gross_Profit",
            "Total_Units",
            "Gross_Margin_%",
            "Profit_Per_Unit"
        ]
    ]
)
# Calculate revenue and profit contribution

total_sales = product_analysis["Total_Sales"].sum()
total_profit = product_analysis["Total_Gross_Profit"].sum()

product_analysis["Revenue_Contribution_%"] = (
    product_analysis["Total_Sales"] / total_sales
) * 100

product_analysis["Profit_Contribution_%"] = (
    product_analysis["Total_Gross_Profit"] / total_profit
) * 100

print("\nFinal Product Profitability Analysis:")
print(
    product_analysis[
        [
            "Product Name",
            "Total_Sales",
            "Total_Gross_Profit",
            "Gross_Margin_%",
            "Profit_Per_Unit",
            "Revenue_Contribution_%",
            "Profit_Contribution_%"
        ]
    ]
)
# Division-Level Profitability Analysis

division_analysis = (
    df.groupby("Division")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Units=("Units", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

# Calculate division-level gross margin
division_analysis["Gross_Margin_%"] = (
    division_analysis["Total_Gross_Profit"]
    / division_analysis["Total_Sales"]
) * 100

# Calculate profit per unit
division_analysis["Profit_Per_Unit"] = (
    division_analysis["Total_Gross_Profit"]
    / division_analysis["Total_Units"]
)

print("\nDivision-Level Profitability:")
print(division_analysis)
# Division Revenue and Profit Contribution

total_division_sales = division_analysis["Total_Sales"].sum()
total_division_profit = division_analysis["Total_Gross_Profit"].sum()

division_analysis["Revenue_Contribution_%"] = (
    division_analysis["Total_Sales"] / total_division_sales
) * 100

division_analysis["Profit_Contribution_%"] = (
    division_analysis["Total_Gross_Profit"] / total_division_profit
) * 100

print("\nDivision Contribution Analysis:")
print(
    division_analysis[
        [
            "Division",
            "Total_Sales",
            "Total_Gross_Profit",
            "Gross_Margin_%",
            "Profit_Per_Unit",
            "Revenue_Contribution_%",
            "Profit_Contribution_%"
        ]
    ]
)
# Margin Risk Classification

def classify_margin(margin):
    if margin < 30:
        return "High Risk"
    elif margin <= 60:
        return "Moderate Risk"
    else:
        return "Healthy"


product_analysis["Margin_Risk"] = (
    product_analysis["Gross_Margin_%"]
    .apply(classify_margin)
)

print("\nProduct Margin Risk Analysis:")
print(
    product_analysis[
        [
            "Product Name",
            "Gross_Margin_%",
            "Total_Sales",
            "Total_Gross_Profit",
            "Profit_Per_Unit",
            "Margin_Risk"
        ]
    ].sort_values("Gross_Margin_%")
)
# Calculate cost ratio
product_analysis["Cost_Ratio_%"] = (
    product_analysis["Total_Cost"]
    / product_analysis["Total_Sales"]
) * 100

print("\nProduct Cost Ratio:")
print(
    product_analysis[
        [
            "Product Name",
            "Total_Sales",
            "Total_Cost",
            "Gross_Margin_%",
            "Cost_Ratio_%"
        ]
    ].sort_values("Cost_Ratio_%", ascending=False)
)
import matplotlib.pyplot as plt

# Cost vs Sales Diagnostic

# Labeled Cost vs Sales Diagnostic

plt.figure(figsize=(12, 8))

plt.scatter(
    product_analysis["Total_Cost"],
    product_analysis["Total_Sales"]
)

for _, row in product_analysis.iterrows():
    plt.annotate(
        row["Product Name"],
        (row["Total_Cost"], row["Total_Sales"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.xlabel("Total Cost")
plt.ylabel("Total Sales")
plt.title("Cost vs Sales by Product")
plt.grid(True)
plt.tight_layout()
plt.close()
# Sales-to-Cost Ratio

product_analysis["Sales_Cost_Ratio"] = (
    product_analysis["Total_Sales"]
    / product_analysis["Total_Cost"]
)

print("\nSales-to-Cost Ratio:")
print(
    product_analysis[
        [
            "Product Name",
            "Total_Sales",
            "Total_Cost",
            "Sales_Cost_Ratio",
            "Gross_Margin_%"
        ]
    ].sort_values("Sales_Cost_Ratio")
)
# Pareto Analysis - Profit

profit_pareto = product_analysis.sort_values(
    "Total_Gross_Profit",
    ascending=False
).copy()

profit_pareto["Cumulative_Profit"] = (
    profit_pareto["Total_Gross_Profit"].cumsum()
)

profit_pareto["Cumulative_Profit_%"] = (
    profit_pareto["Cumulative_Profit"]
    / profit_pareto["Total_Gross_Profit"].sum()
) * 100

print("\nProfit Pareto Analysis:")
print(
    profit_pareto[
        [
            "Product Name",
            "Total_Gross_Profit",
            "Profit_Contribution_%",
            "Cumulative_Profit_%" 
        ]
    ]
)
# Pareto Analysis - Revenue

revenue_pareto = product_analysis.sort_values(
    "Total_Sales",
    ascending=False
).copy()

revenue_pareto["Cumulative_Revenue"] = (
    revenue_pareto["Total_Sales"].cumsum()
)

revenue_pareto["Cumulative_Revenue_%"] = (
    revenue_pareto["Cumulative_Revenue"]
    / revenue_pareto["Total_Sales"].sum()
) * 100

print("\nRevenue Pareto Analysis:")
print(
    revenue_pareto[
        [
            "Product Name",
            "Total_Sales",
            "Revenue_Contribution_%",
            "Cumulative_Revenue_%"
        ]
    ]
)
# Monthly Margin Analysis

df["Order_Month"] = df["Order Date"].dt.to_period("M")

monthly_analysis = (
    df.groupby("Order_Month")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

monthly_analysis["Gross_Margin_%"] = (
    monthly_analysis["Total_Gross_Profit"]
    / monthly_analysis["Total_Sales"]
) * 100

print("\nMonthly Margin Analysis:")
print(monthly_analysis)
# Margin Volatility

margin_volatility = monthly_analysis["Gross_Margin_%"].std()

print("\nMargin Volatility:")
print("Monthly margin standard deviation:", margin_volatility)
# Monthly Gross Margin Trend

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_analysis["Order_Month"].astype(str),
    monthly_analysis["Gross_Margin_%"],
    marker="o"
)

plt.xlabel("Order Month")
plt.ylabel("Gross Margin (%)")
plt.title("Monthly Gross Margin Trend")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.close()
# Product Portfolio Segmentation

sales_threshold = product_analysis["Total_Sales"].median()
margin_threshold = product_analysis["Gross_Margin_%"].median()

print("\nPortfolio Segmentation Thresholds:")
print("Median Sales:", sales_threshold)
print("Median Gross Margin:", margin_threshold)
# Product Portfolio Classification

def classify_product(row):
    high_sales = row["Total_Sales"] >= sales_threshold
    high_margin = row["Gross_Margin_%"] >= margin_threshold

    if high_sales and high_margin:
        return "Star"
    elif high_sales and not high_margin:
        return "Margin Risk"
    elif not high_sales and high_margin:
        return "Potential"
    else:
        return "Low Priority"


product_analysis["Portfolio_Category"] = (
    product_analysis.apply(classify_product, axis=1)
)

print("\nProduct Portfolio Segmentation:")
print(
    product_analysis[
        [
            "Product Name",
            "Total_Sales",
            "Gross_Margin_%",
            "Total_Gross_Profit",
            "Portfolio_Category"
        ]
    ].sort_values(
        ["Portfolio_Category", "Total_Gross_Profit"],
        ascending=[True, False]
    )
)
# Product Action Recommendations

action_map = {
    "Star": "Protect & Grow",
    "Margin Risk": "Repricing / Cost Review",
    "Potential": "Growth Investigation",
    "Low Priority": "Rationalization Review"
}

product_analysis["Recommended_Action"] = (
    product_analysis["Portfolio_Category"]
    .map(action_map)
)

print("\nProduct Action Recommendations:")
print(
    product_analysis[
        [
            "Product Name",
            "Portfolio_Category",
            "Total_Sales",
            "Total_Gross_Profit",
            "Gross_Margin_%",
            "Recommended_Action"
        ]
    ].sort_values(
        "Total_Gross_Profit",
        ascending=False
    )
)
# Refined Margin Risk Classification

def classify_risk(row):
    low_margin = row["Gross_Margin_%"] < 60
    high_profit_contribution = row["Profit_Contribution_%"] >= 5

    if low_margin and high_profit_contribution:
        return "Critical Margin Risk"
    elif low_margin and not high_profit_contribution:
        return "Margin Review"
    elif not low_margin and high_profit_contribution:
        return "Core Profit Driver"
    else:
        return "Efficient / Growth Opportunity"


product_analysis["Risk_Severity"] = (
    product_analysis.apply(classify_risk, axis=1)
)

print("\nRefined Margin Risk Analysis:")
print(
    product_analysis[
        [
            "Product Name",
            "Gross_Margin_%",
            "Profit_Contribution_%",
            "Total_Gross_Profit",
            "Risk_Severity"
        ]
    ].sort_values(
        "Profit_Contribution_%",
        ascending=False
    )
)
# Save Final Product Analysis

import os

os.makedirs("data/processed", exist_ok=True)

product_analysis.to_csv(
    "data/processed/product_profitability_analysis.csv",
    index=False
)

print("\nFinal product analysis saved successfully.")
# Save Division-Level Analysis

division_analysis.to_csv(
    "data/processed/division_profitability_analysis.csv",
    index=False
)

print("Division analysis saved successfully.")
# Save Monthly Margin Analysis

monthly_analysis.to_csv(
    "data/processed/monthly_margin_analysis.csv",
    index=False
)

print("Monthly margin analysis saved successfully.")
# Create Combined Pareto Analysis

pareto_analysis = product_analysis[
    [
        "Product Name",
        "Total_Sales",
        "Total_Gross_Profit",
        "Revenue_Contribution_%",
        "Profit_Contribution_%"
    ]
].copy()

# Sort by profit contribution
pareto_analysis = pareto_analysis.sort_values(
    "Profit_Contribution_%",
    ascending=False
)

pareto_analysis["Cumulative_Profit_%"] = (
    pareto_analysis["Profit_Contribution_%"].cumsum()
)

# Calculate cumulative revenue in the same product order
pareto_analysis["Cumulative_Revenue_%"] = (
    pareto_analysis["Revenue_Contribution_%"].cumsum()
)

pareto_analysis.to_csv(
    "data/processed/pareto_analysis.csv",
    index=False
)

print("Pareto analysis saved successfully.")