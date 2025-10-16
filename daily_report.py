import pandas as pd
from datetime import date
import os

# Paths
DATA_DIR = "data"
REPORT_DIR = "reports"

os.makedirs(REPORT_DIR, exist_ok=True)

# Read CSVs
orders = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"))
products = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
users = pd.read_csv(os.path.join(DATA_DIR, "users.csv"))

# Merge orders with products to get product names
orders = orders.merge(products[['product_id', 'product_name']], on='product_id')

# Filter orders for today
today_str = date.today().strftime("%Y-%m-%d")
daily_orders = orders[orders['order_date'] == today_str]

# Compute total revenue
daily_orders['total'] = daily_orders['quantity'] * daily_orders['price']
total_revenue = daily_orders['total'].sum()

# Top 5 products
top_products = daily_orders.groupby('product_name')['total'].sum().sort_values(ascending=False).head(5)

# Top 5 users
top_users = daily_orders.groupby('user_id')['total'].sum().sort_values(ascending=False).head(5)
top_users = top_users.reset_index().merge(users, on='user_id')

# Export to Excel
report_file = os.path.join(REPORT_DIR, f"daily_sales_{today_str}.xlsx")
with pd.ExcelWriter(report_file, engine='xlsxwriter') as writer:
    daily_orders.to_excel(writer, sheet_name='Orders', index=False)
    pd.DataFrame({'Total Revenue': [total_revenue]}).to_excel(writer, sheet_name='Summary', index=False)
    top_products.to_frame().to_excel(writer, sheet_name='Top Products')
    top_users[['user_id', 'name', 'total']].to_excel(writer, sheet_name='Top Users', index=False)

print(f"Daily sales report generated: {report_file}")
