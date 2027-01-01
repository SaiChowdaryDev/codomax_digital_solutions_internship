Sales Data Analysis (Week 2 Project)

An intermediate Python data analysis project using Pandas and Matplotlib to clean a raw sales dataset, analyze monthly revenue, top-performing products, and city-wise sales, generate visual charts, and summarize key business insights.

Files

sales_data.csv — Sample sales dataset (85 orders across Jan–Jun 2026) with intentional missing values in City, Quantity, and Unit_Price.

sales_data_analysis.py — Data cleaning, analysis, chart generation, and insights script.

monthly_sales_trend.png — Line chart showing monthly revenue trends.

product_and_city_sales.png — Side-by-side bar charts comparing revenue by product and by city.

Features

Inspects and cleans missing values (City filled with mode; Quantity and Unit_Price filled with per-product median).

Computes Total_Sales and aggregates revenue by month, product, and city.

Generates and saves two labeled Matplotlib charts.

Prints a concise Sales Insights Summary from the cleaned dataset.

How to Run

Option 1: Google Colab

Open Google Colab and create a new notebook.

Upload sales_data.csv using the Files icon on the left sidebar.

Paste the contents of sales_data_analysis.py into a code cell and run it (Shift + Enter).

Option 2: VS Code / Terminal

pip install pandas matplotlib
python sales_data_analysis.py


Key Sales Insights (Sample Dataset)

Total Cleaned Revenue: ₹44,82,100 across 85 orders (7 missing values cleaned).

Peak Sales Month: January 2026 (₹8,47,500), followed by April 2026 (₹8,10,500).

Top Product: Laptop generated ₹25,30,000 (56.4% of total revenue), followed by Smartphone (₹8,40,000).

Leading City: Hyderabad generated ₹17,49,900 (39.0% of total revenue), followed by Vijayawada (₹8,71,000) and Mumbai (₹8,62,700).

Charts<img width="1275" height="720" alt="Code_Generated_Image" src="https://github.com/user-attachments/assets/aa386b97-5008-420e-92c3-390e92768630" />

