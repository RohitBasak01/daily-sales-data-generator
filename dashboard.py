import streamlit as st
import pandas as pd
from datetime import date

st.title("Daily Sales Dashboard")

today_str = date.today().strftime("%Y-%m-%d")
report_file = f"reports/daily_sales_{today_str}.xlsx"

# Read Excel sheets
orders = pd.read_excel(report_file, sheet_name='Orders')
summary = pd.read_excel(report_file, sheet_name='Summary')
top_products = pd.read_excel(report_file, sheet_name='Top Products')
top_users = pd.read_excel(report_file, sheet_name='Top Users')

st.subheader("Total Revenue")
st.metric("Revenue Today", f"${summary['Total Revenue'][0]:,.2f}")

st.subheader("Top Products")
st.bar_chart(top_products.set_index('product_name'))

st.subheader("Top Users")
st.dataframe(top_users)
