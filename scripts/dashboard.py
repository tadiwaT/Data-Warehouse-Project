import dash
from dash import dcc, html
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# Database connection details
db_config = {
    'user': 'root',              # Your MySQL username
    'password': 'tadiwa',        # Your MySQL password
    'host': 'localhost',         # Use 'localhost' if MySQL is on the same machine
    'database': 'myDB'          # Your database name
}

# Create a SQLAlchemy engine
engine = create_engine(f"mysql+mysqlconnector://{db_config['user']}:{db_config['password']}@{db_config['host']}/{db_config['database']}")

# Load Sales Data
query = """
SELECT sd.Date, cd.CustomerID, cd.CustomerName, pd.ProductID, pd.ProductName, pd.Category, 
       sf.Quantity, sf.UnitPrice, sf.TotalAmount
FROM SalesFact sf
JOIN DateDimension sd ON sf.DateID = sd.DateID
JOIN CustomerDimension cd ON sf.CustomerID = cd.CustomerID
JOIN ProductDimension pd ON sf.ProductID = pd.ProductID
"""
sales_data = pd.read_sql(query, engine)

# Data Preparation
# Convert Date column to datetime
sales_data['Date'] = pd.to_datetime(sales_data['Date'])

# Total sales by category
total_sales_by_category = sales_data.groupby('Category')['TotalAmount'].sum().reset_index()

# Monthly sales trend
sales_data['Month'] = sales_data['Date'].dt.to_period('M')
monthly_sales_trend = sales_data.groupby('Month')['TotalAmount'].sum().reset_index()

# Convert 'Month' to string for JSON serialization
monthly_sales_trend['Month'] = monthly_sales_trend['Month'].astype(str)

# Top 5 customers by revenue
top_customers = sales_data.groupby('CustomerName')['TotalAmount'].sum().nlargest(5).reset_index()

# Initialize the Dash app
app = dash.Dash(__name__)

# Layout of the dashboard
app.layout = html.Div([
    html.H1("Business Intelligence Dashboard"),
    
    dcc.Graph(
        id='sales-by-category',
        figure=px.bar(total_sales_by_category, x='Category', y='TotalAmount',
                       title='Total Sales by Category')
    ),
    
    dcc.Graph(
        id='monthly-sales-trend',
        figure=px.line(monthly_sales_trend, x='Month', y='TotalAmount',
                       title='Sales Trend Over Months')
    ),
    
    dcc.Graph(
        id='top-customers-pie-chart',
        figure=px.pie(top_customers, names='CustomerName', values='TotalAmount',
                       title='Top 5 Customers Contribution to Revenue')
    )
])

# Run the app
if __name__ == '__main__':
    app.run(debug=True)