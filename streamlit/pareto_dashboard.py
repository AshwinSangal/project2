import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def prepare_pareto(df):
    pareto = (df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False).reset_index())
    pareto.columns = ["Product", "Revenue"]
    pareto["Revenue %"] = (pareto["Revenue"]/pareto["Revenue"].sum())*100
    pareto["Cumulative %"] = (pareto["Revenue %"].cumsum())
    return pareto

def pareto_kpis(df):
    pareto = prepare_pareto(df)
    total_products = len(pareto)
    top20 = max(1, int(total_products * 0.20))
    contribution = (pareto.head(top20)["Revenue"].sum()/pareto["Revenue"].sum())*100
    anchors = len(pareto[pareto["Cumulative %"] <= 80])
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Products",total_products)
    c2.metric("Top 20% Revenue",f"{contribution:.2f}%")
    c3.metric("Revenue Anchor Products",anchors)

def pareto_chart(df):
    pareto = prepare_pareto(df)
    fig = go.Figure()
    fig.add_bar(x=pareto["Product"],y=pareto["Revenue"],name="Revenue")
    fig.add_scatter(x=pareto["Product"],y=pareto["Cumulative %"],mode="lines+markers",yaxis="y2",name="Cumulative %")
    fig.update_layout(title="Pareto Analysis",yaxis=dict(title="Revenue"),yaxis2=dict(title="Cumulative %",overlaying="y",side="right",range=[0,100]),xaxis=dict(showticklabels=False))
    st.plotly_chart(fig,use_container_width=True)

def revenue_anchors(df):
    pareto = prepare_pareto(df)
    anchors = pareto[pareto["Cumulative %"] <= 80]
    st.subheader("Revenue Anchor Products")
    st.dataframe(anchors,use_container_width=True)

def long_tail(df):
    pareto = prepare_pareto(df)
    tail = pareto[pareto["Cumulative %"] > 80]
    st.subheader("Long Tail Products")
    st.dataframe(tail,use_container_width=True,height=350)

def top_products(df):
    revenue = (df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False).head(20).reset_index())
    fig = px.bar(revenue,x="Revenue",y="product_detail",orientation="h",color="Revenue",title="Top Revenue Products")
    st.plotly_chart(fig,use_container_width=True)

def contribution_table(df):
    pareto = prepare_pareto(df)
    st.subheader("Product Contribution")
    st.dataframe(pareto,use_container_width=True,height=450)
    csv = pareto.to_csv(index=False)
    st.download_button("Download Pareto Report",csv,"pareto_report.csv","text/csv")
    
def executive_insights(df):
    pareto = prepare_pareto(df)
    anchors = len(pareto[pareto["Cumulative %"] <= 80])
    concentration = (pareto.head(max(1,int(len(pareto)*0.20)))["Revenue"].sum()/pareto["Revenue"].sum())*100
    st.subheader("Executive Insights")
    st.info(f"""
• {anchors} products generate approximately 80% of total revenue.
• Top 20% of products contribute {concentration:.2f}% of total revenue.
• Products beyond the 80% cumulative threshold represent the long-tail assortment.
• Consider focusing promotions, inventory planning, and pricing strategies on the anchor products while evaluating long-tail items for optimization.
""")

def show_pareto_dashboard(df):
    st.title("📈 Pareto Dashboard")
    st.markdown("---")
    pareto_kpis(df)
    st.markdown("---")
    pareto_chart(df)
    st.markdown("---")
    col1,col2 = st.columns(2)
    with col1:
        revenue_anchors(df)
    with col2:
        long_tail(df)
    st.markdown("---")
    top_products(df)
    st.markdown("---")
    contribution_table(df)
    st.markdown("---")
    executive_insights(df)