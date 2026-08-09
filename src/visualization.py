import os
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

class Visualization:
    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/charts", exist_ok=True)

    def revenue_by_category(self):
        revenue = self.df.groupby("product_category")["Revenue"].sum().reset_index()
        fig = px.bar(revenue,x="product_category",y="Revenue",color="product_category",title="Revenue by Category")
        fig.write_html("outputs/charts/revenue_by_category.html")

    def revenue_by_store(self):
        revenue = self.df.groupby("store_location")["Revenue"].sum().reset_index()
        fig = px.bar(revenue,x="store_location",y="Revenue",color="store_location",title="Revenue by Store")
        fig.write_html("outputs/charts/revenue_by_store.html")

    def top_products(self):
        top = self.df.groupby("product_detail")["Revenue"].sum()
        top = top.nlargest(15).reset_index()
        fig = px.bar(top,x="Revenue",y="product_detail",orientation="h",title="Top Revenue Products")
        fig.write_html("outputs/charts/top_products.html")

    def category_pie(self):
        revenue = self.df.groupby("product_category")["Revenue"].sum().reset_index()
        fig = px.pie(revenue,names="product_category",values="Revenue",title="Revenue Share by Category")
        fig.write_html("outputs/charts/category_pie.html")

    def product_type_revenue(self):
        revenue = self.df.groupby("product_type")["Revenue"].sum().reset_index()
        revenue = revenue.sort_values("Revenue",ascending=False)
        fig = px.bar(revenue.head(20),x="Revenue",y="product_type",orientation="h",title="Revenue by Product Type")
        fig.write_html("outputs/charts/product_type_revenue.html")

    def revenue_histogram(self):
        fig = px.histogram(self.df,x="Revenue",nbins=40,title="Revenue Distribution")
        fig.write_html("outputs/charts/revenue_histogram.html")

    def quantity_histogram(self):
        fig = px.histogram(self.df,x="transaction_qty",nbins=20,title="Transaction Quantity Distribution")
        fig.write_html("outputs/charts/quantity_histogram.html")
        
    def quantity_vs_revenue(self):
        fig = px.scatter(self.df,x="transaction_qty",y="Revenue",color="product_category",hover_data=["product_detail"],title="Quantity vs Revenue")
        fig.write_html("outputs/charts/quantity_vs_revenue.html")

    def revenue_boxplot(self):
        fig = px.box(self.df,x="product_category",y="Revenue",color="product_category",title="Revenue Boxplot")
        fig.write_html("outputs/charts/revenue_boxplot.html")

    def treemap(self):
        revenue = self.df.groupby(["product_category","product_type"])["Revenue"].sum().reset_index()
        fig = px.treemap(revenue,path=["product_category","product_type"],values="Revenue",title="Revenue Treemap")
        fig.write_html("outputs/charts/revenue_treemap.html")

    def sunburst_chart(self):
        revenue = self.df.groupby(["product_category", "product_type"])["Revenue"].sum().reset_index()
        fig = px.sunburst(revenue,path=["product_category", "product_type"],values="Revenue",title="Revenue Sunburst Chart")
        fig.write_html("outputs/charts/sunburst_chart.html")
        
    def funnel_chart(self):
        revenue = self.df.groupby("product_category")["Revenue"].sum().sort_values(ascending=False).reset_index()
        fig = go.Figure(go.Funnel(y=revenue["product_category"],x=revenue["Revenue"]))
        fig.update_layout(title="Revenue Funnel")
        fig.write_html("outputs/charts/funnel_chart.html")

    def pareto_chart(self):
        revenue = self.df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False)
        pareto = revenue.reset_index()
        pareto.columns = ["Product","Revenue"]
        pareto["Cumulative"] = (pareto["Revenue"].cumsum()/pareto["Revenue"].sum()) * 100
        fig = go.Figure()
        fig.add_bar(x=pareto["Product"],y=pareto["Revenue"],name="Revenue")
        fig.add_scatter(x=pareto["Product"],y=pareto["Cumulative"],mode="lines+markers",name="Cumulative %")
        fig.update_layout(title="Pareto Analysis")
        fig.write_html("outputs/charts/pareto_plotly.html")
        
    def bubble_chart(self):
        summary = self.df.groupby("product_detail").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum")).reset_index()
        fig = px.scatter(summary,x="Quantity",y="Revenue",size="Revenue",hover_name="product_detail",title="Bubble Chart")
        fig.write_html("outputs/charts/bubble_chart.html")
        
    def revenue_heatmap(self):
        pivot = self.df.pivot_table(values="Revenue",index="store_location",columns="product_category",aggfunc="sum",fill_value=0)
        fig = px.imshow(pivot,text_auto=True,title="Revenue Heatmap")
        fig.write_html("outputs/charts/revenue_heatmap.html")

    def category_comparison(self):
        summary = self.df.groupby("product_category").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum")).reset_index()
        fig = px.scatter(summary,x="Quantity",y="Revenue",color="product_category",size="Revenue",title="Category Comparison")
        fig.write_html("outputs/charts/category_comparison.html")

    def store_comparison(self):
        revenue = self.df.groupby("store_location")["Revenue"].sum().reset_index()
        fig = px.bar(revenue,x="store_location",y="Revenue",color="Revenue",title="Store Comparison")
        fig.write_html("outputs/charts/store_comparison.html")
  
    def product_efficiency(self):
        summary = self.df.groupby("product_detail").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum")).reset_index()
        summary["Efficiency"] = (summary["Revenue"]/summary["Quantity"])
        fig = px.bar(summary.sort_values("Efficiency",ascending=False).head(20),x="Efficiency",y="product_detail",orientation="h",title="Product Efficiency")
        fig.write_html("outputs/charts/product_efficiency.html")

    def store_category_matrix(self):
        pivot = self.df.pivot_table(values="Revenue",index="store_location",columns="product_category",aggfunc="sum",fill_value=0)
        fig = px.imshow(pivot,text_auto=True,title="Store Category Matrix")
        fig.write_html("outputs/charts/store_category_matrix.html")
        
    def violin_plot(self):
        fig = px.violin(self.df,x="product_category",y="Revenue",color="product_category",box=True,title="Revenue Distribution by Category")
        fig.write_html("outputs/charts/violin_plot.html")
        
    def monthly_revenue_trend(self):
        if "transaction_date" not in self.df.columns:
            return
        self.df["transaction_date"] = pd.to_datetime(self.df["transaction_date"])
        monthly = (self.df.groupby(self.df["transaction_date"].dt.to_period("M"))["Revenue"].sum().reset_index())
        monthly["transaction_date"] = monthly["transaction_date"].astype(str)
        fig = px.line(monthly,x="transaction_date",y="Revenue",markers=True,title="Monthly Revenue Trend")
        fig.write_html("outputs/charts/monthly_revenue_trend.html")

    def waterfall_chart(self):
        revenue = (self.df.groupby("product_category")["Revenue"].sum().reset_index())
        fig = go.Figure(go.Waterfall(x=revenue["product_category"],y=revenue["Revenue"]))
        fig.update_layout(title="Revenue Waterfall")
        fig.write_html("outputs/charts/waterfall_chart.html")
    
    def donut_chart(self):
        revenue = self.df.groupby("product_category")["Revenue"].sum().reset_index()
        fig = px.pie(revenue,names="product_category",values="Revenue",hole=0.45,title="Revenue Donut Chart")
        fig.write_html("outputs/charts/donut_chart.html")

    def product_type_chart(self):
        revenue = (self.df.groupby("product_type")["Revenue"].sum().nlargest(15).reset_index())
        fig = px.bar(revenue,x="Revenue",y="product_type",orientation="h",title="Top Product Types")
        fig.write_html("outputs/charts/product_type_chart.html")

    def store_pie(self):
        revenue = (self.df.groupby("store_location")["Revenue"].sum().reset_index())
        fig = px.pie(revenue,names="store_location",values="Revenue",title="Store Revenue Share")
        fig.write_html("outputs/charts/store_pie.html")

    def revenue_density(self):
        fig = px.density_contour(self.df,x="transaction_qty",y="Revenue",title="Revenue Density")
        fig.write_html("outputs/charts/revenue_density.html")

    def strip_plot(self):
        fig = px.strip(self.df,x="product_category",y="Revenue",color="product_category",title="Revenue Strip Plot")
        fig.write_html("outputs/charts/strip_plot.html")

    def area_chart(self):
        revenue = (self.df.groupby("product_category")["Revenue"].sum().reset_index())
        fig = px.area(revenue,x="product_category",y="Revenue",title="Revenue Area Chart")
        fig.write_html("outputs/charts/area_chart.html")
    def scatter_matrix(self):
        fig = px.scatter_matrix(self.df,dimensions=["Revenue","transaction_qty","unit_price"],color="product_category")
        fig.write_html("outputs/charts/scatter_matrix.html")

    def dashboard_summary(self):
        summary = (self.df.groupby("product_category").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum")).reset_index())
        fig = px.bar(summary,x="product_category",y="Revenue",color="Quantity",title="Dashboard Summary")
        fig.write_html("outputs/charts/dashboard_summary.html")
        
    def run_part3(self):
        print("=" * 60)
        print("VISUALIZATION PART 3")
        print("=" * 60)
        self.monthly_revenue_trend()
        self.waterfall_chart()
        self.donut_chart()
        self.product_type_chart()
        self.store_pie()
        self.revenue_density()
        self.strip_plot()
        self.area_chart()
        self.scatter_matrix()
        self.dashboard_summary()
        print("\nVisualization Part 3 Completed Successfully.")

    def run_part2(self):
        print("="*60)
        print("VISUALIZATION PART 2")
        print("="*60)
        self.sunburst_chart()
        self.funnel_chart()
        self.pareto_chart()
        self.bubble_chart()
        self.revenue_heatmap()
        self.category_comparison()
        self.store_comparison()
        self.product_efficiency()
        self.store_category_matrix()
        self.violin_plot()
        print("\nVisualization Part 2 Completed Successfully.")
        
    def run_part1(self):
        print("="*60)
        print("VISUALIZATION PART 1")
        print("="*60)
        self.revenue_by_category()
        self.revenue_by_store()
        self.top_products()
        self.category_pie()
        self.product_type_revenue()
        self.revenue_histogram()
        self.quantity_histogram()
        self.quantity_vs_revenue()
        self.revenue_boxplot()
        self.treemap()
        print("\nVisualization Part 1 Completed.")