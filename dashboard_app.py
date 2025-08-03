import pandas as pd
import streamlit as st

# Load data
df = pd.read_csv('/Users/saurabh/Desktop/Saurabh Internship/Supermart Grocery Sales - Retail Analytics Dataset.csv')

st.title("🛒 Supermart Grocery Sales Dashboard")

# Filters
region = st.selectbox("Select Region", options=df['Region'].unique())
filtered_df = df[df['Region'] == region]

st.subheader(f"Sales Data for Region: {region}")
st.dataframe(filtered_df)

# KPIs
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
avg_discount = filtered_df['Discount'].mean()

st.metric("Total Sales", f"₹{total_sales:,.2f}")
st.metric("Total Profit", f"₹{total_profit:,.2f}")
st.metric("Avg. Discount", f"{avg_discount:.2%}")

# Plotly Charts (optional)
import plotly.express as px
sales_by_category = filtered_df.groupby('Category')['Sales'].sum().reset_index()
fig = px.bar(sales_by_category, x='Category', y='Sales', title='Sales by Category')
st.plotly_chart(fig)
