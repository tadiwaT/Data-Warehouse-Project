import pandas as pd
import mysql.connector

# Database connection details
db_config = {
    'host': 'localhost',         # Use 'localhost' if MySQL is on the same machine
    'user': 'root',            # Your MySQL username
    'password': 'tadiwa',        # Your MySQL password
    'database': 'myDB'  
}

# Read the CSV dataset
data = pd.read_csv('data.csv', parse_dates=['Date'], dayfirst=True)

# Create a database connection
conn = mysql.connector.connect(**db_config)
cursor = conn.cursor()

# Populate DateDimension
for index, row in data.iterrows():
    date = row['Date']
    year = date.year
    month = date.month
    day = date.day
    quarter = (month - 1) // 3 + 1

    # Check for duplicates
    cursor.execute("SELECT DateID FROM DateDimension WHERE Date = %s", (date,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO DateDimension (Date, Year, Month, Day, Quarter) VALUES (%s, %s, %s, %s, %s)",
                       (date, year, month, day, quarter))
        conn.commit()

# Populate CustomerDimension
for index, row in data.iterrows():
    customer_id = row['CustomerID']
    customer_name = row['CustomerName']
    city = row.get('City', None)  # Add if you have city data
    country = row.get('Country', None)  # Add if you have country data

    # Check for duplicates
    cursor.execute("SELECT CustomerID FROM CustomerDimension WHERE CustomerID = %s", (customer_id,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO CustomerDimension (CustomerID, CustomerName, City, Country) VALUES (%s, %s, %s, %s)",
                       (customer_id, customer_name, city, country))
        conn.commit()

# Populate ProductDimension
for index, row in data.iterrows():
    product_id = row['ProductID']
    product_name = row['ProductName']
    category = row['Category']
    unit_price = row['UnitPrice']

    # Check for duplicates
    cursor.execute("SELECT ProductID FROM ProductDimension WHERE ProductID = %s", (product_id,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO ProductDimension (ProductID, ProductName, Category, UnitPrice) VALUES (%s, %s, %s, %s)",
                       (product_id, product_name, category, unit_price))
        conn.commit()

# Populate SalesFact
for index, row in data.iterrows():
    transaction_id = row['TransactionID']
    date = row['Date']

    # Get DateID
    cursor.execute("SELECT DateID FROM DateDimension WHERE Date = %s", (date,))
    date_id = cursor.fetchone()[0]

    customer_id = row['CustomerID']
    product_id = row['ProductID']
    quantity = row['Quantity']
    unit_price = row['UnitPrice']
    total_amount = row['TotalAmount']

    cursor.execute("INSERT INTO SalesFact (DateID, CustomerID, ProductID, Quantity, UnitPrice, TotalAmount) VALUES (%s, %s, %s, %s, %s, %s)",
                   (date_id, customer_id, product_id, quantity, unit_price, total_amount))
    conn.commit()

# Close the cursor and connection
cursor.close()
conn.close()

print("Data loaded successfully!")