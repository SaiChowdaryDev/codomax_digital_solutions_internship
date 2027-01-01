# Week 2 — Sales Data Analysis Using Python (Pandas & Matplotlib)
# Loads a sales CSV file, cleans missing values, computes monthly sales,
# top products, and sales by city, generates 2 charts, and prints insights.

import pandas as pd
import matplotlib.pyplot as plt


def main():
    # Step 1: Load the sales CSV file
    df = pd.read_csv("sales_data.csv")
    print("=== Raw Dataset Info ===")
    print(f"Total rows: {len(df)}")
    print("\nMissing values BEFORE cleaning:")
    print(df.isnull().sum())

    # Step 2: Clean missing values with Pandas
    # - Convert Order_Date to datetime
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    # - Fill missing City values with "Unknown" (or mode)
    df["City"] = df["City"].fillna(df["City"].mode()[0])

    # - Fill missing Quantity with the median quantity per product
    df["Quantity"] = df["Quantity"].fillna(
        df.groupby("Product")["Quantity"].transform("median")
    )

    # - Fill missing Unit_Price with the median price of that product
    df["Unit_Price"] = df["Unit_Price"].fillna(
        df.groupby("Product")["Unit_Price"].transform("median")
    )

    # Ensure Quantity is an integer
    df["Quantity"] = df["Quantity"].round().astype(int)

    print("\nMissing values AFTER cleaning:")
    print(df.isnull().sum())

    # Calculate Total_Sales and Month
    df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

    # Step 3: Find monthly sales, top products, and sales by city
    monthly_sales = df.groupby("Month")["Total_Sales"].sum().sort_index()
    product_sales = (
        df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
    )
    city_sales = df.groupby("City")["Total_Sales"].sum().sort_values(ascending=False)

    print("\n=== Monthly Sales (INR) ===")
    for month, total in monthly_sales.items():
        print(f"{month}: Rs. {total:,.0f}")

    print("\n=== Top Products by Revenue (INR) ===")
    for product, total in product_sales.items():
        print(f"{product:<12}: Rs. {total:,.0f}")

    print("\n=== Sales by City (INR) ===")
    for city, total in city_sales.items():
        print(f"{city:<12}: Rs. {total:,.0f}")

    # Step 4: Create 2 charts for the results
    plt.rcParams.update({"axes.edgecolor": "#cccccc", "axes.linewidth": 0.8})

    # Chart 1: Monthly Sales Trend (Line Chart)
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.plot(
        monthly_sales.index,
        monthly_sales.values / 100000,
        marker="o",
        linewidth=2.5,
        markersize=7,
        color="#2563eb",
    )
    for x, y in zip(monthly_sales.index, monthly_sales.values / 100000):
        ax.annotate(
            f"₹{y:.2f}L",
            (x, y),
            textcoords="offset points",
            xytext=(0, 10),
            ha="center",
            fontsize=9,
            fontweight="bold",
            color="#1e293b",
        )
    ax.set_title("Monthly Sales Trend (Jan–Jun 2026)", fontsize=13, fontweight="bold", pad=14)
    ax.set_xlabel("Month", fontsize=10)
    ax.set_ylabel("Total Sales (₹ Lakhs)", fontsize=10)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_ylim(0, max(monthly_sales.values / 100000) * 1.2)
    plt.tight_layout()
    plt.savefig("monthly_sales_trend.png", dpi=150)
    plt.close()

    # Chart 2: Top Products & Sales by City (Side-by-Side Bar Charts)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Left: Top Products
    prod_sorted = product_sales.sort_values(ascending=True)
    axes[0].barh(
        prod_sorted.index,
        prod_sorted.values / 100000,
        color="#0d9488",
        height=0.6,
    )
    for i, val in enumerate(prod_sorted.values / 100000):
        axes[0].text(val + 0.15, i, f"₹{val:.2f}L", va="center", fontsize=8.5, color="#1e293b")
    axes[0].set_title("Revenue by Product", fontsize=12, fontweight="bold", pad=10)
    axes[0].set_xlabel("Total Sales (₹ Lakhs)", fontsize=10)
    axes[0].spines["top"].set_visible(False)
    axes[0].spines["right"].set_visible(False)
    axes[0].grid(axis="x", linestyle="--", alpha=0.4)
    axes[0].set_xlim(0, max(prod_sorted.values / 100000) * 1.22)

    # Right: Sales by City
    city_sorted = city_sales.sort_values(ascending=True)
    axes[1].barh(
        city_sorted.index,
        city_sorted.values / 100000,
        color="#f59e0b",
        height=0.55,
    )
    for i, val in enumerate(city_sorted.values / 100000):
        axes[1].text(val + 0.15, i, f"₹{val:.2f}L", va="center", fontsize=8.5, color="#1e293b")
    axes[1].set_title("Revenue by City", fontsize=12, fontweight="bold", pad=10)
    axes[1].set_xlabel("Total Sales (₹ Lakhs)", fontsize=10)
    axes[1].spines["top"].set_visible(False)
    axes[1].spines["right"].set_visible(False)
    axes[1].grid(axis="x", linestyle="--", alpha=0.4)
    axes[1].set_xlim(0, max(city_sorted.values / 100000) * 1.22)

    fig.suptitle("Sales Breakdown: Top Products & Cities", fontsize=14, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig("product_and_city_sales.png", dpi=150)
    plt.close()

    # Step 5: Print concise sales insights summary
    total_revenue = df["Total_Sales"].sum()
    best_month = monthly_sales.idxmax()
    best_month_val = monthly_sales.max()
    top_product = product_sales.idxmax()
    top_product_pct = (product_sales.max() / total_revenue) * 100
    top_city = city_sales.idxmax()
    top_city_pct = (city_sales.max() / total_revenue) * 100

    print("\n=== Sales Insights Summary ===")
    print(f"- Total cleaned revenue : Rs. {total_revenue:,.0f} across {len(df)} orders.")
    print(f"- Peak sales month      : {best_month} (Rs. {best_month_val:,.0f}).")
    print(
        f"- Top-selling product   : {top_product} (Rs. {product_sales.max():,.0f}, "
        f"{top_product_pct:.1f}% of total revenue)."
    )
    print(
        f"- Leading city          : {top_city} (Rs. {city_sales.max():,.0f}, "
        f"{top_city_pct:.1f}% of total revenue)."
    )
    print("\nCharts saved: monthly_sales_trend.png, product_and_city_sales.png")


if __name__ == "__main__":
    main()