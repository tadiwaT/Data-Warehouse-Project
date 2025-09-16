# Data Warehouse Project

## Project Overview
This project involves designing and implementing a data warehouse for a retail company to analyze sales performance.

## Dataset
- The dataset used for this project is sourced from [Kaggle].
- It contains the following columns:
  - TransactionID
  - Date
  - CustomerID
  - CustomerName
  - ProductID
  - ProductName
  - Category
  - Quantity
  - UnitPrice
  - TotalAmount

## Star Schema Design
![Entity-Relationship Diagram](./documentation/ERD.png)

## Implementation Steps
1. **Data Warehouse Design**:
   - Designed a star schema with appropriate fact and dimension tables.
2. **Database Implementation**:
   - Created tables in MySQL/PostgreSQL with defined primary and foreign keys.
3. **Data Loading**:
   - Developed a Python script to load data while avoiding duplicates.
4. **OLAP Operations**:
   - Performed roll-up, drill-down, slice, and dice operations using Pandas.
5. **Business Intelligence Dashboard**:
   - Created interactive visualizations using Plotly/Dash.

## Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/tadiwaT/DataWarehouseProject.git

Navigate to the project directory:
bash

cd DataWarehouseProject
Install the required packages:
bash

pip install -r requirements.txt
Run the data load script:
bash

python scripts/load_data.py
Launch the dashboard:
bash

python scripts/dashboard.py
Author
Tadiwa Tawonameso