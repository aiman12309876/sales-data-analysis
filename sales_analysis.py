import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('sales_data.csv')

print("=" * 60)
print("SALES DATA ANALYSIS".center(60))
print("=" * 60)

print("\n[1] Dataset Shape:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\n[2] Column Names:")
print(df.columns.tolist())

print("\n[3] Missing Values:")
print(df.isnull().sum())

print("\n[4] Duplicate Order IDs:")
print(f"Duplicate Orders: {df['Order_ID'].duplicated().sum()}")

print("\n[5] Customer Repeat Rate:")
customer_counts = df['Customer_ID'].value_counts()
repeat_customers = customer_counts[customer_counts > 1].count()
print(f"Repeat Customers: {repeat_customers} out of {len(customer_counts)}")

print("\n[6] Payment Method Distribution:")
print(df['Payment_Method'].value_counts())

print("\n[7] Order Status Distribution:")
print(df['Order_Status'].value_counts())

print("\n[8] Top 5 Products by Revenue:")
top_products = df.groupby('Product')['Total_Amount'].sum().sort_values(ascending=False)
print(top_products.head())

print("\n[9] Revenue by Marketing Channel:")
channel_revenue = df.groupby('Marketing_Channel')['Total_Amount'].sum().sort_values(ascending=False)
print(channel_revenue)

print("\n[10] Monthly Sales Trend:")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Total_Amount'].sum()
print(monthly_sales)

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE".center(60))
print("=" * 60)