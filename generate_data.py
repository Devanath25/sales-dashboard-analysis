import pandas as pd
import numpy as np
from datetime import timedelta, date
import random
import os

def generate_superstore_data(num_rows=1000):
    np.random.seed(42)
    random.seed(42)

    regions = ['East', 'West', 'Central', 'South']
    categories = ['Furniture', 'Office Supplies', 'Technology']
    sub_categories = {
        'Furniture': ['Bookcases', 'Chairs', 'Labels', 'Tables', 'Furnishings'],
        'Office Supplies': ['Appliances', 'Binders', 'Envelopes', 'Fasteners', 'Supplies', 'Paper', 'Art'],
        'Technology': ['Accessories', 'Copiers', 'Machines', 'Phones']
    }
    segments = ['Consumer', 'Corporate', 'Home Office']

    data = []
    
    start_date = date(2021, 1, 1)
    end_date = date(2024, 12, 31)
    date_range_days = (end_date - start_date).days

    for i in range(1, num_rows + 1):
        order_id = f"CA-{random.randint(2021, 2024)}-{random.randint(100000, 199999)}"
        
        # Random date between 2021 and 2024
        days_offset = random.randint(0, date_range_days)
        order_date = start_date + timedelta(days=days_offset)
        
        # Ship date is 1 to 7 days after order date
        ship_date = order_date + timedelta(days=random.randint(1, 7))
        
        customer_name = f"Customer_{random.randint(1, 100)}"
        segment = random.choice(segments)
        region = random.choice(regions)
        category = random.choice(categories)
        sub_category = random.choice(sub_categories[category])
        product_name = f"{sub_category} Product {random.randint(1, 50)}"
        
        sales = round(random.uniform(10.0, 5000.0), 2)
        quantity = random.randint(1, 14)
        discount = round(random.choice([0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3]), 2)
        
        # Profit is related to sales and discount (higher discount = lower profit or loss)
        profit_margin = random.uniform(0.1, 0.4)
        profit = round((sales * profit_margin) - (sales * discount * 1.5), 2)

        data.append([
            order_id, order_date.strftime('%Y-%m-%d'), ship_date.strftime('%Y-%m-%d'),
            customer_name, segment, region, category, sub_category, product_name,
            sales, quantity, discount, profit
        ])

    df = pd.DataFrame(data, columns=[
        'Order ID', 'Order Date', 'Ship Date', 'Customer Name', 'Segment',
        'Region', 'Category', 'Sub-Category', 'Product Name', 'Sales',
        'Quantity', 'Discount', 'Profit'
    ])

    return df

if __name__ == "__main__":
    df = generate_superstore_data(1000)
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    os.makedirs('notebooks', exist_ok=True)
    os.makedirs('visuals', exist_ok=True)
    
    output_path = 'data/superstore.csv'
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} rows and saved to {output_path}")
