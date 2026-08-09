import streamlit as st
import pandas as pd
import plotly.express as px

def show_product_dashboard(df):
    st.header("Product Analysis Dashboard")
    st.markdown("---")
    
    revenue = (df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False).head(15).reset_index())
    fig = px.bar(revenue,x="Revenue",y="product_detail",orientation="h",color="Revenue",title="Top 15 Revenue Products")
    st.plotly_chart(fig, use_container_width=True)
    
    qty = (df.groupby("product_detail")["transaction_qty"].sum().sort_values(ascending=False).head(15).reset_index())
    fig = px.bar(qty,x="transaction_qty",y="product_detail",orientation="h",color="transaction_qty",title="Top 15 Selling Products")
    st.plotly_chart(fig, use_container_width=True)
    
    scatter = (df.groupby("product_detail").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum")).reset_index())
    fig = px.scatter(scatter,x="Quantity",y="Revenue",size="Revenue",hover_name="product_detail",title="Popularity vs Revenue")
    st.plotly_chart(fig, use_container_width=True)
    
    scatter["Efficiency"] = (scatter["Revenue"]/scatter["Quantity"])
    efficiency = (scatter.sort_values("Efficiency",ascending=False).head(20))
    fig = px.bar(efficiency,x="Efficiency",y="product_detail",orientation="h",title="Most Efficient Products")
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("Product Summary")
    st.dataframe(scatter.sort_values("Revenue",ascending=False),use_container_width=True,height=500)
    csv = scatter.to_csv(index=False)
    st.download_button("Download Product Report",csv,"product_report.csv","text/csv")