import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("sales_data.csv")

# Add Columns
df['date'] = pd.to_datetime(df['date'])
df['revenue'] = df['quantity'] * df['price']
df['month'] = df['date'].dt.month

# Title
st.title("📊 Sales Dashboard")

# ---------------- KPIs ----------------
st.header("Key Performance Indicators")
col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"₹{df['revenue'].sum():,.0f}")
col2.metric("Total Orders", len(df))
col3.metric("Total Quantity Sold", df['quantity'].sum())

# ---------------- Revenue By Product ----------------
st.header("Revenue by Product")
product_rev = df.groupby('product')['revenue'].sum()
st.bar_chart(product_rev)

# ---------------- Monthly Revenue ----------------
st.header("Monthly Revenue Trend")
monthly_rev = df.groupby('month')['revenue'].sum()
st.line_chart(monthly_rev)

# ---------------- Category Revenue ----------------
st.header("Category-wise Revenue")
category_rev = df.groupby('category')['revenue'].sum()
st.bar_chart(category_rev)

# ---------------- Region Revenue ----------------
st.header("Region-wise Revenue")
region_rev = df.groupby('region')['revenue'].sum()
st.bar_chart(region_rev)

# ---------------- Show Raw Data ----------------
st.header("Raw Data")
st.dataframe(df)
