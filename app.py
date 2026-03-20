import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Page config
st.set_page_config(page_title="Sales Dashboard & Trend Analysis", page_icon="📈", layout="wide")
st.title("Sales Dashboard & Trend Analysis")

# Load data
@st.cache_data
def load_data():
    try:
        return pd.read_csv("data/superstore.csv")
    except FileNotFoundError:
        return pd.DataFrame() # Fallback

df = load_data()

if df.empty:
    st.error("Data not found. Please ensure 'data/superstore.csv' exists.")
    st.stop()

# Data preprocessing
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Year'] = df['Order Date'].dt.year

# Sidebar Filters
st.sidebar.header("Filter Options")

# Region Filter
regions = df['Region'].unique()
selected_regions = st.sidebar.multiselect("Select Region", options=regions, default=regions)

# Category Filter
categories = df['Category'].unique()
selected_categories = st.sidebar.multiselect("Select Category", options=categories, default=categories)

# Year Filter
min_year = int(df['Year'].min())
max_year = int(df['Year'].max())
selected_years = st.sidebar.slider("Select Year Range", min_value=min_year, max_value=max_year, value=(min_year, max_year))

# Filter the dataframe
filtered_df = df[
    (df['Region'].isin(selected_regions)) &
    (df['Category'].isin(selected_categories)) &
    (df['Year'] >= selected_years[0]) &
    (df['Year'] <= selected_years[1])
]

# KPI Cards
st.markdown("### Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df['Order ID'].nunique()
top_region = filtered_df.groupby('Region')['Sales'].sum().idxmax() if not filtered_df.empty else "N/A"

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Top Region (Sales)", top_region)

st.markdown("---")

# Charts Layout
col_chart1, col_chart2 = st.columns(2)

# Chart 1: Monthly Sales Trend (Plotly line chart)
with col_chart1:
    st.subheader("Monthly Sales Trend")
    monthly_sales = filtered_df.groupby(filtered_df['Order Date'].dt.to_period('M'))['Sales'].sum().reset_index()
    monthly_sales['Order Date'] = monthly_sales['Order Date'].astype(str)
    
    if not monthly_sales.empty:
        fig1 = px.line(monthly_sales, x='Order Date', y='Sales', markers=True, title="Sales Over Time", labels={'Order Date': 'Month'})
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.warning("No data available for this selection.")

# Chart 2: Sales by Category (Plotly bar chart)
with col_chart2:
    st.subheader("Sales by Category")
    category_sales = filtered_df.groupby('Category')['Sales'].sum().reset_index()
    
    if not category_sales.empty:
        fig2 = px.bar(category_sales, x='Category', y='Sales', color='Category', title="Sales Distribution by Category")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.warning("No data available for this selection.")

col_chart3, col_chart4 = st.columns(2)

# Chart 3: Profit by Region (Plotly bar chart)
with col_chart3:
    st.subheader("Profit by Region")
    region_profit = filtered_df.groupby('Region')['Profit'].sum().reset_index()
    
    if not region_profit.empty:
        fig3 = px.bar(region_profit, x='Region', y='Profit', color='Region', title="Profitability by Region")
        st.plotly_chart(fig3, use_container_width=True)
    else:
        st.warning("No data available for this selection.")

# Chart 4: Top 10 Products by Sales (Plotly horizontal bar)
with col_chart4:
    st.subheader("Top 10 Products by Sales")
    top_products = filtered_df.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index()
    
    if not top_products.empty:
        fig4 = px.bar(top_products, x='Sales', y='Product Name', orientation='h', title="Top Performing Products")
        fig4.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig4, use_container_width=True)
    else:
        st.warning("No data available for this selection.")
