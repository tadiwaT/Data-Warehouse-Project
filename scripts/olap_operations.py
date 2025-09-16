import pandas as pd
import mysql.connector

# Database connection details
db_config = {
    'host': 'localhost',         # Use 'localhost' if MySQL is on the same machine
    'user': 'root',            # Your MySQL username
    'password': 'tadiwa',        # Your MySQL password
    'database': 'myDB'             # Your database name
}

# Create a database connection
conn = mysql.connector.connect(**db_config)

# Load Sales Data
query = """
SELECT sd.Date, cd.CustomerID, cd.CustomerName, pd.ProductID, pd.ProductName, pd.Category, 
       sf.Quantity, sf.UnitPrice, sf.TotalAmount
FROM SalesFact sf
JOIN DateDimension sd ON sf.DateID = sd.DateID
JOIN CustomerDimension cd ON sf.CustomerID = cd.CustomerID
JOIN ProductDimension pd ON sf.ProductID = pd.ProductID
"""
sales_data = pd.read_sql(query, conn)

# Close the database connection
conn.close()

# Perform OLAP Operations

# 1. Roll-up: Total sales aggregated by Category
rollup_sales = sales_data.groupby('Category')['TotalAmount'].sum().reset_index()
print("Roll-up: Total sales by Category:")
print(rollup_sales)

# 2. Drill-down: Sales broken down by Product within a category
category = 'Electronics'  # Change as needed
drilldown_sales = sales_data[sales_data['Category'] == category].groupby('ProductName')['TotalAmount'].sum().reset_index()
print(f"\nDrill-down: Sales in {category} by Product:")
print(drilldown_sales)

# 3. Slice: Select sales only for a specific date range (e.g., November 2023)
# Adjust the date range based on your dataset
date_range_sales = sales_data[(sales_data['Date'] >= '2023-11-01') & (sales_data['Date'] < '2023-12-01')]
print("\nSlice: Sales for November 2023:")
print(date_range_sales)

# 4. Dice: Select sales for a given Category and Customer
selected_category = 'Home Goods'  # Change as needed
selected_customer = 'C001'  # Change as needed
dice_sales = sales_data[(sales_data['Category'] == selected_category) & (sales_data['CustomerID'] == selected_customer)]
print(f"\nDice: Sales for {selected_category} by {selected_customer}:")
print(dice_sales)