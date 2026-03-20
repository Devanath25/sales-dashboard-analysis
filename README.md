# Sales Dashboard & Trend Analysis

## Overview
This project is a comprehensive Sales Dashboard & Trend Analysis tool built using Python. It includes a synthetic data generator that creates a realistic "Superstore" dataset. The project performs Exploratory Data Analysis (EDA) on the data through a Jupyter Notebook and visualizes key business metrics via an interactive Streamlit dashboard.

## Folder Structure
```
sales-dashboard/
│
├── data/                  # Contains the generated dataset
│   └── superstore.csv     # The synthetic Sales dataset
│
├── notebooks/             # Contains Jupyter notebooks
│   └── eda_analysis.ipynb # Notebook with EDA and generated charts
│
├── visuals/               # Output directory for PNG charts from the EDA
│   ├── monthly_sales_trend.png
│   ├── sales_by_category.png
│   ├── profit_by_region.png
│   ├── top_10_products.png
│   ├── discount_vs_profit.png
│   └── sales_heatmap.png
│
├── app.py                 # The Streamlit dashboard application
├── generate_data.py       # Script to generate the synthetic dataset
├── create_notebook.py     # Script to generate the EDA notebook automatically
└── requirements.txt       # Project dependencies
```

## Tech Stack
- **Python**: Core programming language
- **Pandas**: Data manipulation and analysis
- **Matplotlib & Seaborn**: Static data visualization used in the EDA Notebook
- **Plotly**: Interactive data visualization used in the Streamlit App
- **Streamlit**: Web application framework for the dashboard
- **Jupyter**: Interactive computing environment for EDA

## Installation Steps

1. **Clone or Download the Repository**
2. **Navigate to the Project Directory**:
   ```bash
   cd sales-dashboard
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

### 1. Generate the Dataset
Run the data generator script to create the `superstore.csv` file with 1000 records of synthetic sales data:
```bash
python generate_data.py
```

### 2. Execute the EDA Notebook
Open the Jupyter notebook or execute it using nbconvert to perform EDA and generate static charts into the `visuals/` directory:
```bash
python -m jupyter nbconvert --to notebook --execute --inplace notebooks/eda_analysis.ipynb
```
*(Or simply open `notebooks/eda_analysis.ipynb` in your Jupyter environment and run all cells)*

### 3. Run the Streamlit Dashboard
Launch the interactive Streamlit dashboard to explore sales across regions, categories, and years:
```bash
python -m streamlit run app.py
```

## Dataset Description
The generated dataset (`data/superstore.csv`) consists of the following columns:
- **Order ID**: A unique identifier for the order
- **Order Date**: The date the order was placed (2021-2024)
- **Ship Date**: The date the order was shipped
- **Customer Name**: Fictional customer name
- **Segment**: Customer segment (Consumer, Corporate, Home Office)
- **Region**: Sales region (East, West, Central, South)
- **Category**: Product category (Furniture, Office Supplies, Technology)
- **Sub-Category**: Product sub-category
- **Product Name**: Fictional product name
- **Sales**: Total sales value for the order
- **Quantity**: Number of items ordered
- **Discount**: Discount applied (0% to 50%)
- **Profit**: Calculated profit based on sales, margins, and discounts

## Screenshots
*(Add screenshots of the EDA visuals and the Streamlit dashboard here after running the application)*
