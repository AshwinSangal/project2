import streamlit as st
import pandas as pd
import plotly.express as px

def show_kpi_dashboard(df):
    st.title("KPI Dashboard")
    st.markdown("---")
    total_revenue = df["Revenue"].sum()
    total_transactions = df["transaction_id"].nunique()
    total_quantity = df["transaction_qty"].sum()
    avg_order = total_revenue / total_transactions
    avg_price = df["unit_price"].mean()
    best_store = (df.groupby("store_location")["Revenue"].sum().idxmax())
    best_category = (df.groupby("product_category")["Revenue"].sum().idxmax())
    top_product = (df.groupby("product_detail")["Revenue"].sum().idxmax())
    c1, c2, c3 = st.columns(3)
    c1.metric("Revenue",f"${total_revenue:,.2f}")
    c2.metric("Transactions",total_transactions)
    c3.metric("Quantity",total_quantity)
    c4, c5, c6 = st.columns(3)
    c4.metric("Average Order",f"${avg_order:.2f}")
    c5.metric("Average Price",f"${avg_price:.2f}")
    c6.metric("Best Store",best_store)
    st.markdown("---")
    left, right = st.columns(2)
    with left:
        category = (df.groupby("product_category")["Revenue"].sum().reset_index())
        fig = px.bar(category,x="product_category",y="Revenue",color="Revenue",title="Revenue by Category")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        store = (df.groupby("store_location")["Revenue"].sum().reset_index())
        fig = px.pie(store,names="store_location",values="Revenue",hole=.4,title="Store Contribution")
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    st.subheader("Executive Summary")
    st.success(f"""
Total Revenue : ${total_revenue:,.2f}
Top Product : {top_product}
Best Category : {best_category}
Best Store : {best_store}
Average Order Value : ${avg_order:.2f}
""")