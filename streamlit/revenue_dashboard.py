import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def revenue_kpis(df):
    total_revenue = df["Revenue"].sum()
    total_transactions = df["transaction_id"].nunique()
    avg_order = total_revenue / total_transactions
    avg_price = df["unit_price"].mean()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue",f"${total_revenue:,.2f}")
    c2.metric("Transactions",f"{total_transactions:,}")
    c3.metric("Avg Order Value",f"${avg_order:.2f}")
    c4.metric("Avg Unit Price",f"${avg_price:.2f}")

def revenue_store_chart(df):
    revenue = (df.groupby("store_location")["Revenue"].sum().reset_index())
    fig = px.bar(revenue,x="store_location",y="Revenue",color="store_location",title="Revenue by Store")
    st.plotly_chart(fig,use_container_width=True)

def revenue_category_chart(df):
    revenue = (df.groupby("product_category")["Revenue"].sum().reset_index())
    fig = px.bar(revenue,x="product_category",y="Revenue",color="product_category",title="Revenue by Category")
    st.plotly_chart(fig,use_container_width=True)

def hourly_revenue_chart(df):
    temp = df.copy()
    temp["transaction_time"] = pd.to_datetime(temp["transaction_time"].astype(str),format="%H:%M:%S",errors="coerce")
    temp["Hour"] = temp["transaction_time"].dt.hour
    hourly = (temp.groupby("Hour")["Revenue"].sum().reset_index())
    fig = px.line(hourly,x="Hour",y="Revenue",markers=True,title="Hourly Revenue Trend")
    fig.update_layout(xaxis_title="Hour of Day",yaxis_title="Revenue")
    st.plotly_chart(fig,use_container_width=True)

def minute_revenue_chart(df):
    temp = df.copy()
    temp["transaction_time"] = pd.to_datetime(temp["transaction_time"].astype(str),format="%H:%M:%S",errors="coerce")
    temp["Minute"] = temp["transaction_time"].dt.strftime("%H:%M")
    minute = (temp.groupby("Minute")["Revenue"].sum().reset_index())
    fig = px.line(minute,x="Minute",y="Revenue",title="Revenue by Transaction Time")
    fig.update_layout(xaxis_title="Time",yaxis_title="Revenue")
    st.plotly_chart(fig,use_container_width=True)

def revenue_share(df):
    revenue = (df.groupby("product_category")["Revenue"].sum().reset_index())
    fig = px.pie(revenue,names="product_category",values="Revenue",hole=.45,title="Revenue Share")
    st.plotly_chart(fig,use_container_width=True)

def top_revenue_products(df):
    top = (df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False).head(20).reset_index())
    fig = px.bar(top,x="Revenue",y="product_detail",orientation="h",color="Revenue",title="Top 20 Revenue Products")
    st.plotly_chart(fig, use_container_width=True)

def bottom_revenue_products(df):
    bottom = (
df.groupby("product_detail")["Revenue"].sum().sort_values().head(20).reset_index())
    fig = px.bar(bottom,x="Revenue",y="product_detail",orientation="h",color="Revenue",title="Bottom 20 Revenue Products")
    st.plotly_chart(fig, use_container_width=True)

def revenue_heatmap(df):
    heat = df.pivot_table(values="Revenue",index="store_location",columns="product_category",aggfunc="sum",fill_value=0)
    fig = px.imshow(heat,text_auto=True,aspect="auto",title="Revenue Heatmap")
    st.plotly_chart(fig, use_container_width=True)

def pareto_chart(df):
    revenue = (df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False).reset_index())
    revenue["Cumulative"] = (revenue["Revenue"].cumsum()/revenue["Revenue"].sum()) * 100
    fig = go.Figure()
    fig.add_bar(x=revenue["product_detail"],y=revenue["Revenue"],name="Revenue")
    fig.add_scatter(x=revenue["product_detail"],y=revenue["Cumulative"],mode="lines",yaxis="y2",name="Cumulative %")
    fig.update_layout(title="Pareto Analysis",yaxis=dict(title="Revenue"),yaxis2=dict(title="Cumulative %",overlaying="y",side="right",range=[0, 100]),xaxis=dict(showticklabels=False))
    st.plotly_chart(fig, use_container_width=True)

def revenue_summary(df):
    summary = (df.groupby("product_category").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum"),Products=("product_detail", "nunique")).reset_index())
    st.subheader("Revenue Summary")
    st.dataframe(summary,use_container_width=True)
    csv = summary.to_csv(index=False)
    st.download_button("Download Revenue Summary",csv,"revenue_summary.csv","text/csv")
    
def show_revenue_dashboard(df):
    st.title("💰 Revenue Dashboard")
    st.markdown("---")
    revenue_kpis(df)
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        revenue_store_chart(df)
    with col2:
        revenue_category_chart(df)
    st.markdown("---")
    col3, col4 = st.columns(2)
    with col3:
        hourly_revenue_chart(df)
    with col4:
        revenue_share(df)
    st.markdown("---")
    minute_revenue_chart(df)
    st.markdown("---")
    col5, col6 = st.columns(2)
    with col5:
        top_revenue_products(df)
    with col6:
        bottom_revenue_products(df)
    st.markdown("---")
    revenue_heatmap(df)
    st.markdown("---")
    pareto_chart(df)
    st.markdown("---")
    revenue_summary(df)