import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns\

class CategoryAnalysis:
    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/charts", exist_ok=True)
        os.makedirs("outputs/csv", exist_ok=True)

    def revenue_by_category(self):
        revenue = (self.df.groupby("product_category")["Revenue"].sum().sort_values(ascending=False))
        print("\nRevenue by Category")
        print(revenue)
        revenue.to_csv("outputs/csv/category_revenue.csv")
        plt.figure(figsize=(10,6))
        sns.barplot(x=revenue.values,y=revenue.index)
        plt.title("Revenue by Category")
        plt.xlabel("Revenue")
        plt.ylabel("Category")
        plt.tight_layout()
        plt.savefig("outputs/charts/category_revenue.png")
        plt.close()
        return revenue

    def quantity_by_category(self):
        quantity = (self.df.groupby("product_category")["transaction_qty"].sum().sort_values(ascending=False))
        print("\nQuantity by Category")
        print(quantity)
        quantity.to_csv("outputs/csv/category_quantity.csv")
        plt.figure(figsize=(10,6))
        sns.barplot(x=quantity.values,y=quantity.index)
        plt.title("Units Sold by Category")
        plt.xlabel("Units Sold")
        plt.tight_layout()
        plt.savefig("outputs/charts/category_quantity.png")
        plt.close()
        return quantity

    def product_type_revenue(self):
        revenue = (self.df.groupby(["product_category","product_type"])["Revenue"].sum().reset_index())
        revenue.to_csv("outputs/csv/product_type_revenue.csv",index=False)
        print("\nRevenue by Product Type")
        print(revenue.head(20))
        return revenue

    def category_summary(self):
        summary = (self.df.groupby("product_category").agg(Total_Revenue=("Revenue","sum"),Total_Quantity=("transaction_qty","sum"),Average_Price=("unit_price","mean"),Products=("product_detail","nunique")).sort_values("Total_Revenue",ascending=False))
        summary.to_csv("outputs/csv/category_summary.csv")
        print("\nCategory Summary")
        print(summary)
        return summary

    def category_heatmap(self):
        pivot = self.df.pivot_table(values="Revenue",index="store_location",columns="product_category",aggfunc="sum",fill_value=0)
        plt.figure(figsize=(10,6))
        sns.heatmap(pivot,annot=True,cmap="YlGnBu",fmt=".0f")
        plt.title("Revenue Heatmap")
        plt.tight_layout()
        plt.savefig("outputs/charts/category_heatmap.png")
        plt.close()

    def store_category_performance(self):
        performance = (self.df.groupby(["store_location","product_category"])["Revenue"].sum().reset_index())
        performance.to_csv("outputs/csv/store_category_performance.csv",index=False)
        plt.figure(figsize=(12,6))
        sns.barplot(data=performance,x="store_location",y="Revenue",hue="product_category")
        plt.title("Store Category Performance")
        plt.xticks(rotation=20)
        plt.tight_layout()
        plt.savefig("outputs/charts/store_category_performance.png")
        plt.close()

    def product_count(self):
        count = (self.df.groupby("product_category")["product_detail"].nunique())
        plt.figure(figsize=(8,5))
        count.plot(kind="pie",autopct="%1.1f%%")
        plt.ylabel("")
        plt.title("Product Distribution")
        plt.tight_layout()
        plt.savefig("outputs/charts/category_product_count.png")
        plt.close()

    def revenue_share(self):
        revenue = self.revenue_by_category()
        share = revenue / revenue.sum() * 100
        share = share.round(2)
        print("\nRevenue Share (%)")
        print(share)
        share.to_csv("outputs/csv/category_revenue_share.csv")
    def category_drilldown(self):
        drill = (self.df.groupby(["product_category","product_detail"]).agg(Revenue=("Revenue","sum"),Quantity=("transaction_qty","sum")).sort_values("Revenue",ascending=False))
        drill.to_csv("outputs/csv/category_drilldown.csv")
        print("\nCategory Drill Down")
        print(drill.head(20))
        return drill

    def run_analysis(self):
        print("="*60)
        print("CATEGORY ANALYSIS")
        print("="*60)
        self.revenue_by_category()
        self.quantity_by_category()
        self.product_type_revenue()
        self.category_summary()
        self.category_heatmap()
        self.store_category_performance()
        self.product_count()
        self.revenue_share()
        self.category_drilldown()
        print("\nCategory Analysis Completed Successfully.")