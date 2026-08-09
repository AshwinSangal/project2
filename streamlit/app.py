import os
import streamlit as st
import pandas as pd
import plotly.express as px
from product_dashboard import show_product_dashboard
from revenue_dashboard import show_revenue_dashboard
from category_dashboard import show_category_dashboard
from pareto_dashboard import show_pareto_dashboard
from kpi_dashboard import show_kpi_dashboard
from export_center import show_export_center

st.set_page_config(
    page_title="Afficionado Coffee Dashboard",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.main{
    background-color:#f8f9fa;
}
div[data-testid="metric-container"]{
    background:#ffffff;
    border-radius:12px;
    padding:15px;
    box-shadow:0px 2px 8px rgba(0,0,0,.15);
}
h1{
    color:#6F4E37;
}
</style>
""",unsafe_allow_html=True)

@st.cache_data
def load_dataset():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "..", "outputs", "csv", "cleaned_data.csv")
    xlsx_path = os.path.join(base_dir, "..", "data", "coffee_data.xlsx")

    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
    else:
        df = pd.read_excel(xlsx_path)
        df = df.drop_duplicates()
        df["transaction_qty"] = pd.to_numeric(df["transaction_qty"], errors="coerce")
        df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
        df = df[(df["transaction_qty"] > 0) & (df["unit_price"] > 0)]
        df["Revenue"] = df["transaction_qty"] * df["unit_price"]
    return df

df = load_dataset()
st.sidebar.title("☕ Dashboard Filters")
store = st.sidebar.multiselect("Store Location",options=sorted(df["store_location"].unique()),default=sorted(df["store_location"].unique()))
category = st.sidebar.multiselect("Product Category",options=sorted(df["product_category"].unique()),default=sorted(df["product_category"].unique()))
product = st.sidebar.multiselect("Product Type",options=sorted(df["product_type"].unique()),default=sorted(df["product_type"].unique()))
filtered_df = df[(df["store_location"].isin(store))&(df["product_category"].isin(category))&(df["product_type"].isin(product))]

page = st.sidebar.radio("Navigation",["Home","Product Analysis","Revenue Analysis","Category Analysis","Pareto Analysis","KPI Dashboard","Export Center"])

if page == "Home":
    
    st.title("☕ Afficionado Coffee Roasters")
    st.subheader("Product Optimization & Revenue Contribution Dashboard")
    st.markdown("---")
    total_revenue = filtered_df["Revenue"].sum()
    total_qty = filtered_df["transaction_qty"].sum()
    transactions = filtered_df["transaction_id"].nunique()
    avg_order = total_revenue / transactions

    col1,col2,col3,col4=st.columns(4)
    col1.metric("💰 Total Revenue",f"${total_revenue:,.2f}")
    col2.metric("🛒 Transactions",f"{transactions:,}")
    col3.metric("📦 Quantity Sold",f"{total_qty:,}")
    col4.metric("📈 Avg Order",f"${avg_order:.2f}")
    st.markdown("---")

    category_df=filtered_df.groupby("product_category")["Revenue"].sum().reset_index()
    fig=px.bar(category_df,x="product_category",y="Revenue",color="product_category",title="Revenue by Category")
    st.plotly_chart(fig,use_container_width=True)

    store_df=filtered_df.groupby("store_location")["Revenue"].sum().reset_index()
    fig2=px.bar(store_df,x="store_location",y="Revenue",color="store_location",title="Revenue by Store")
    st.plotly_chart(fig2,use_container_width=True)

    top=filtered_df.groupby("product_detail")["Revenue"].sum()
    top=top.nlargest(10).reset_index()
    fig3=px.bar(top,x="Revenue",y="product_detail",orientation="h",title="Top Revenue Products")
    st.plotly_chart(fig3,use_container_width=True)

    pie=filtered_df.groupby("product_category")["Revenue"].sum().reset_index()
    fig4=px.pie(pie,names="product_category",values="Revenue",hole=.45,title="Revenue Share")
    st.plotly_chart(fig4,use_container_width=True)
    st.markdown("---")

    st.subheader("Dataset Preview")
    st.dataframe(filtered_df,use_container_width=True,height=400)

elif page == "Product Analysis":
    show_product_dashboard(filtered_df)

elif page == "Revenue Analysis":
    show_revenue_dashboard(filtered_df)
    
elif page == "Category Analysis":
    show_category_dashboard(filtered_df)

elif page == "Pareto Analysis":
    show_pareto_dashboard(filtered_df)

elif page == "KPI Dashboard":
    show_kpi_dashboard(filtered_df)

elif page == "Export Center":
    show_export_center(filtered_df)
    
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Dataset Information")
st.sidebar.write(f"**Rows:** {filtered_df.shape[0]:,}")
st.sidebar.write(f"**Columns:** {filtered_df.shape[1]}")
st.sidebar.write(f"**Stores:** {filtered_df['store_location'].nunique()}")
st.sidebar.write(f"**Categories:** {filtered_df['product_category'].nunique()}")
st.sidebar.write(f"**Products:** {filtered_df['product_detail'].nunique()}")
st.sidebar.markdown("---")
st.sidebar.info("""
Use the filters above to explore sales across
different stores, categories, and product types.""")
st.markdown("---")
st.markdown(
    """
    <div style='text-align:center;
                padding:20px;
                color:gray;
                font-size:15px;'>
    <h3>☕ Afficionado Coffee Roasters Analytics Dashboard</h3>
    <p>
    Product Optimization & Revenue Contribution Analysis
    </p>
    <p>
    Built with <b>Python</b>,
    <b>Pandas</b>,
    <b>Plotly</b>,
    and <b>Streamlit</b>
    </p>
    <p>
    © 2026 | Developed by Ashwin Sangal
    </p>
    </div>
    """,unsafe_allow_html=True)