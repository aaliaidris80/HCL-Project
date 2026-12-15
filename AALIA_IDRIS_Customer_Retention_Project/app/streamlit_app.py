from pathlib import Path
import sys
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.prepare_data import load_data, clean_orders

st.set_page_config(page_title="Customer Retention Intelligence", page_icon="📈", layout="wide")
st.title("Customer Retention & Revenue Intelligence")
st.caption("Explore purchasing patterns, repeat behaviour and category performance.")

orders, customers = load_data()
orders = clean_orders(orders)
completed = orders[orders.order_status == "Completed"].copy()

with st.sidebar:
    st.header("Dashboard filters")
    cities = ["All"] + sorted(customers.city.unique().tolist())
    city = st.selectbox("Customer city", cities)
    categories = ["All"] + sorted(orders.category.unique().tolist())
    category = st.selectbox("Product category", categories)
    channels = ["All"] + sorted(orders.sales_channel.unique().tolist())
    channel = st.selectbox("Sales channel", channels)

filtered = completed.merge(customers[["customer_id","city"]], on="customer_id", how="left")
if city != "All":
    filtered = filtered[filtered.city == city]
if category != "All":
    filtered = filtered[filtered.category == category]
if channel != "All":
    filtered = filtered[filtered.sales_channel == channel]

revenue = filtered.net_revenue.sum()
orders_n = filtered.order_id.nunique()
buyers = filtered.customer_id.nunique()
aov = revenue / orders_n if orders_n else 0
repeat_n = int((filtered.groupby("customer_id").order_id.nunique() >= 2).sum()) if buyers else 0
repeat_pct = repeat_n / buyers * 100 if buyers else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Net revenue", f"₹{revenue:,.0f}")
c2.metric("Completed orders", f"{orders_n:,}")
c3.metric("Unique buyers", f"{buyers:,}")
c4.metric("Repeat buyer rate", f"{repeat_pct:.1f}%")

left,right = st.columns(2)
with left:
    monthly = filtered.assign(month=filtered.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).net_revenue.sum()
    st.subheader("Monthly revenue trend")
    if not monthly.empty:
        st.plotly_chart(px.line(monthly,x="month",y="net_revenue",markers=True,
            labels={"month":"Month","net_revenue":"Revenue (₹)"}),use_container_width=True)
with right:
    category_data = filtered.groupby("category",as_index=False).net_revenue.sum().sort_values("net_revenue",ascending=False)
    st.subheader("Revenue by category")
    if not category_data.empty:
        st.plotly_chart(px.bar(category_data,x="category",y="net_revenue",color="category",
            labels={"category":"Category","net_revenue":"Revenue (₹)"}),use_container_width=True)

st.subheader("Customer purchase frequency")
frequency = filtered.groupby("customer_id",as_index=False).order_id.nunique().rename(columns={"order_id":"orders"})
if not frequency.empty:
    frequency["segment"] = frequency.orders.apply(lambda x: "Repeat" if x >= 2 else "One-time")
    seg = frequency.segment.value_counts().rename_axis("segment").reset_index(name="customers")
    st.plotly_chart(px.pie(seg,names="segment",values="customers",hole=.48),use_container_width=True)

st.subheader("City performance")
city_data = filtered.groupby("city",as_index=False).net_revenue.sum().sort_values("net_revenue",ascending=False)
st.dataframe(city_data, use_container_width=True, hide_index=True)
st.download_button("Download filtered orders", filtered.to_csv(index=False).encode("utf-8"),
                   "filtered_orders.csv","text/csv")
st.caption("Dataset is synthetic and intended for academic demonstration.")
