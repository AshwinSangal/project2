import streamlit as st
import pandas as pd
import plotly.express as px

def category_kpis(df):
    total_categories = df["product_category"].nunique()
    total_types = df["product_type"].nunique()
    best_category = (df.groupby("product_category")["Revenue"].sum().idxmax())
    best_revenue = (df.groupby("product_category")["Revenue"].sum().max())
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Categories", total_categories)
    c2.metric("Product Types", total_types)
    c3.metric("Best Category", best_category)
    c4.metric("Revenue", f"${best_revenue:,.2f}")

def revenue_by_category(df):
    revenue = (df.groupby("product_category")["Revenue"].sum().sort_values(ascending=False).reset_index())
    fig = px.bar(revenue,x="product_category",y="Revenue",color="Revenue",title="Revenue by Category")
    st.plotly_chart(fig, use_container_width=True)

def quantity_by_category(df):
    qty = (df.groupby("product_category")["transaction_qty"].sum().sort_values(ascending=False).reset_index())
    fig = px.bar(qty,x="product_category",y="transaction_qty",color="transaction_qty",title="Quantity Sold by Category")
    st.plotly_chart(fig, use_container_width=True)

def product_type_revenue(df):
    revenue = (df.groupby("product_type")["Revenue"].sum().sort_values(ascending=False).head(20).reset_index())
    fig = px.bar(revenue,x="Revenue",y="product_type",orientation="h",color="Revenue",title="Top Product Types by Revenue")
    st.plotly_chart(fig, use_container_width=True)

def category_treemap(df):
    revenue = (df.groupby(["product_category", "product_type"])["Revenue"].sum().reset_index())
    fig = px.treemap(revenue,path=["product_category", "product_type"],values="Revenue",title="Category Treemap")
    st.plotly_chart(fig, use_container_width=True)

def category_sunburst(df):
    revenue = (df.groupby(["product_category", "product_type"])["Revenue"].sum().reset_index())
    fig = px.sunburst(revenue,path=["product_category", "product_type"],values="Revenue",title="Category Sunburst")
    st.plotly_chart(fig, use_container_width=True)

def store_category_heatmap(df):
    heat = df.pivot_table(values="Revenue",index="store_location",columns="product_category",aggfunc="sum",fill_value=0)
    fig = px.imshow(heat,text_auto=True,aspect="auto",title="Store vs Category Revenue")
    st.plotly_chart(fig, use_container_width=True)

def category_summary(df):
    summary = (
        df.groupby("product_category")
        .agg(
            Revenue=("Revenue", "sum"),
            Quantity=("transaction_qty", "sum"),
            AvgPrice=("unit_price", "mean"),
            Products=("product_detail", "nunique")).sort_values("Revenue", ascending=False).reset_index())
    st.subheader("Category Summary")
    st.dataframe(summary,use_container_width=True,height=400)
    csv = summary.to_csv(index=False)
    st.download_button("Download Category Report",csv,"category_summary.csv","text/csv")

def show_category_dashboard(df):
    st.title("Category Dashboard")
    st.markdown("---")
    category_kpis(df)
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        revenue_by_category(df)
    with col2:
        quantity_by_category(df)
    st.markdown("---")
    product_type_revenue(df)
    st.markdown("---")
    col3, col4 = st.columns(2)
    with col3:
        category_treemap(df)
    with col4:
        category_sunburst(df)
    st.markdown("---")
    store_category_heatmap(df)
    st.markdown("---")
    category_summary(df)