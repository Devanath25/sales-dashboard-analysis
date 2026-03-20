import nbformat as nbf

nb = nbf.v4.new_notebook()

text_1 = """# Exploratory Data Analysis
1. Import libraries (pandas, matplotlib, seaborn)
2. Load data/superstore.csv
3. Data cleaning - check nulls, fix date formats, show shape and dtypes
4. Chart 1: Monthly Sales Trend (line chart)
5. Chart 2: Sales by Category (bar chart)
6. Chart 3: Profit by Region (bar chart)
7. Chart 4: Top 10 Products by Sales (horizontal bar)
8. Chart 5: Discount vs Profit (scatter plot)
9. Chart 6: Sales Heatmap by Month and Category
10. Add markdown explanations before each chart explaining the business insight
Save all charts as PNG files in visuals/ folder."""

code_1 = """import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Ensure visuals directory exists
os.makedirs('../visuals', exist_ok=True)
os.makedirs('visuals', exist_ok=True)

# Set plotting style
plt.style.use('ggplot')
sns.set_theme(style="whitegrid")
"""

text_2 = """## 2 & 3. Load Data and Cleaning
- Load data/superstore.csv
- Check nulls, fix date formats, show shape and dtypes"""

code_2 = """# Load the dataset (use relative path appropriately)
try:
    df = pd.read_csv('../data/superstore.csv')
except FileNotFoundError:
    df = pd.read_csv('data/superstore.csv')

print("Shape:", df.shape)

# Check nulls
print("\\nNull values:\\n", df.isnull().sum())

# Information
print("\\nDtypes before cleaning:\\n", df.dtypes)

# Data cleaning - fix date formats
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print("\\nDtypes after cleaning:\\n", df.dtypes)
"""

text_3 = """## Chart 1: Monthly Sales Trend
**Business Insight**: Analyzing the monthly sales trend helps us understand seasonality and overall sales growth over time. Peaks might correspond to holiday seasons or specific campaigns."""

code_3 = """# Extract Year-Month for grouping
df['YearMonth'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('YearMonth')['Sales'].sum().reset_index()
monthly_sales['YearMonth'] = monthly_sales['YearMonth'].astype(str)

plt.figure(figsize=(12, 6))
sns.lineplot(data=monthly_sales, x='YearMonth', y='Sales', marker='o', color='b')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/monthly_sales_trend.png')
try:
    plt.savefig('visuals/monthly_sales_trend.png')
except:
    pass
plt.show()
"""

text_4 = """## Chart 2: Sales by Category
**Business Insight**: This chart reveals which product categories generate the most revenue, identifying key drivers of our business."""

code_4 = """category_sales = df.groupby('Category')['Sales'].sum().reset_index().sort_values(by='Sales', ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=category_sales, x='Category', y='Sales', palette='Blues_d')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig('../visuals/sales_by_category.png')
try:
    plt.savefig('visuals/sales_by_category.png')
except:
    pass
plt.show()
"""

text_5 = """## Chart 3: Profit by Region
**Business Insight**: Comparing profit across regions highlights the most and least profitable operational areas, indicating where to focus resources or investigate issues."""

code_5 = """region_profit = df.groupby('Region')['Profit'].sum().reset_index().sort_values(by='Profit', ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=region_profit, x='Region', y='Profit', palette='Greens_d')
plt.title('Profit by Region')
plt.xlabel('Region')
plt.ylabel('Total Profit')
plt.tight_layout()
plt.savefig('../visuals/profit_by_region.png')
try:
    plt.savefig('visuals/profit_by_region.png')
except:
    pass
plt.show()
"""

text_6 = """## Chart 4: Top 10 Products by Sales
**Business Insight**: Identifying top-performing products allows us to ensure critical inventory availability and capitalize on high demand."""

code_6 = """top_products = df.groupby('Product Name')['Sales'].sum().reset_index().sort_values(by='Sales', ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(data=top_products, y='Product Name', x='Sales', palette='Oranges_r')
plt.title('Top 10 Products by Sales')
plt.xlabel('Total Sales')
plt.ylabel('Product Name')
plt.tight_layout()
plt.savefig('../visuals/top_10_products.png')
try:
    plt.savefig('visuals/top_10_products.png')
except:
    pass
plt.show()
"""

text_7 = """## Chart 5: Discount vs Profit
**Business Insight**: This scatter plot shows the relationship between discounts given and the profit margin. It helps determine if heavy discounting is eroding profitability."""

code_7 = """plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Discount', y='Profit', hue='Category', alpha=0.6)
plt.title('Discount vs Profit')
plt.xlabel('Discount')
plt.ylabel('Profit')
plt.axhline(0, color='red', linestyle='--')
plt.tight_layout()
plt.savefig('../visuals/discount_vs_profit.png')
try:
    plt.savefig('visuals/discount_vs_profit.png')
except:
    pass
plt.show()
"""

text_8 = """## Chart 6: Sales Heatmap by Month and Category
**Business Insight**: A heatmap visualizes sales multi-dimensionally, pinpointing specific months and categories that perform exceptionally well or poorly."""

code_8 = """df['Month'] = df['Order Date'].dt.month
heatmap_data = df.pivot_table(index='Category', columns='Month', values='Sales', aggfunc='sum')

plt.figure(figsize=(12, 4))
sns.heatmap(heatmap_data, cmap='YlGnBu', annot=False, fmt=".0f")
plt.title('Sales Heatmap by Month and Category')
plt.xlabel('Month')
plt.ylabel('Category')
plt.tight_layout()
plt.savefig('../visuals/sales_heatmap.png')
try:
    plt.savefig('visuals/sales_heatmap.png')
except:
    pass
plt.show()
"""

nb['cells'] = [
    nbf.v4.new_markdown_cell(text_1),
    nbf.v4.new_code_cell(code_1),
    nbf.v4.new_markdown_cell(text_2),
    nbf.v4.new_code_cell(code_2),
    nbf.v4.new_markdown_cell(text_3),
    nbf.v4.new_code_cell(code_3),
    nbf.v4.new_markdown_cell(text_4),
    nbf.v4.new_code_cell(code_4),
    nbf.v4.new_markdown_cell(text_5),
    nbf.v4.new_code_cell(code_5),
    nbf.v4.new_markdown_cell(text_6),
    nbf.v4.new_code_cell(code_6),
    nbf.v4.new_markdown_cell(text_7),
    nbf.v4.new_code_cell(code_7),
    nbf.v4.new_markdown_cell(text_8),
    nbf.v4.new_code_cell(code_8)
]

with open('notebooks/eda_analysis.ipynb', 'w') as f:
    nbf.write(nb, f)
print("Notebook created at notebooks/eda_analysis.ipynb")
