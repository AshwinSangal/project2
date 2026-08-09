import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class ProductAnalysis:

    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/charts", exist_ok=True)
        os.makedirs("outputs/csv", exist_ok=True)

    def total_units_sold(self):
        units = (self.df.groupby("product_detail")["transaction_qty"].sum().sort_values(ascending=False))
        return units

    def revenue_by_product(self):
        revenue = (self.df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False))
        return revenue

    def top_selling_products(self, top_n=10):
        top = self.total_units_sold().head(top_n)
        print("\nTop Selling Products")
        print(top)
        top.to_csv("outputs/csv/top_selling_products.csv")
        plt.figure(figsize=(12,6))
        sns.barplot(x=top.values,y=top.index)
        plt.title(f"Top {top_n} Selling Products")
        plt.xlabel("Units Sold")
        plt.ylabel("Product")
        plt.tight_layout()
        plt.savefig("outputs/charts/top_selling_products.png")
        plt.close()

    def least_selling_products(self, top_n=10):
        bottom = self.total_units_sold().tail(top_n)
        print("\nLeast Selling Products")
        print(bottom)
        bottom.to_csv("outputs/csv/least_selling_products.csv")
        plt.figure(figsize=(12,6))
        sns.barplot(x=bottom.values,y=bottom.index)
        plt.title(f"Least {top_n} Selling Products")
        plt.xlabel("Units Sold")
        plt.ylabel("Product")
        plt.tight_layout()
        plt.savefig("outputs/charts/least_selling_products.png")
        plt.close()

    def highest_revenue_products(self, top_n=10):
        revenue = self.revenue_by_product().head(top_n)
        print("\nHighest Revenue Products")
        print(revenue)
        revenue.to_csv("outputs/csv/highest_revenue_products.csv") 
        plt.figure(figsize=(12,6))
        sns.barplot(x=revenue.values,y=revenue.index)
        plt.title(f"Top {top_n} Revenue Products")
        plt.xlabel("Revenue")
        plt.ylabel("Product")
        plt.tight_layout()
        plt.savefig("outputs/charts/highest_revenue_products.png")
        plt.close()

    def lowest_revenue_products(self, top_n=10):
        revenue = self.revenue_by_product().tail(top_n)
        print("\nLowest Revenue Products")
        print(revenue)
        revenue.to_csv("outputs/csv/lowest_revenue_products.csv")
        plt.figure(figsize=(12,6))
        sns.barplot(x=revenue.values,y=revenue.index)
        plt.title(f"Lowest {top_n} Revenue Products")
        plt.xlabel("Revenue")
        plt.ylabel("Product")
        plt.tight_layout()
        plt.savefig("outputs/charts/lowest_revenue_products.png")
        plt.close()

    def revenue_contribution(self):
        revenue = self.revenue_by_product()
        contribution = (revenue / revenue.sum()) * 100
        contribution = contribution.round(2)
        contribution.to_csv("outputs/csv/revenue_contribution.csv")
        print("\nRevenue Contribution (%)")
        print(contribution.head(20))
        return contribution

    def product_efficiency(self):
        summary = self.df.groupby("product_detail").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum"))
        summary["Efficiency"] = (summary["Revenue"]/summary["Quantity"])
        summary = summary.sort_values("Efficiency",ascending=False)
        summary.to_csv("outputs/csv/product_efficiency.csv")
        print("\nProduct Efficiency")
        print(summary.head(20))
        return summary

    def popularity_vs_revenue(self):
        summary = self.df.groupby("product_detail").agg(Revenue=("Revenue", "sum"),Quantity=("transaction_qty", "sum"))
        plt.figure(figsize=(10,8))
        sns.scatterplot(data=summary,x="Quantity",y="Revenue")
        plt.title("Popularity vs Revenue")
        plt.tight_layout()
        plt.savefig("outputs/charts/popularity_vs_revenue.png")
        plt.close()

    def product_ranking(self):
        ranking = self.df.groupby("product_detail").agg(Total_Revenue=("Revenue", "sum"),Units_Sold=("transaction_qty", "sum"))
        ranking["Revenue Rank"] = (ranking["Total_Revenue"].rank(ascending=False,method="dense"))
        ranking["Sales Rank"] = (ranking["Units_Sold"].rank(ascending=False,method="dense"))
        ranking = ranking.sort_values("Revenue Rank")
        ranking.to_csv("outputs/csv/product_ranking.csv")
        print("\nProduct Ranking")
        print(ranking.head(20))
        return ranking

    def run_analysis(self):
        print("=" * 60)
        print("PRODUCT ANALYSIS")
        print("=" * 60)
        self.top_selling_products()
        self.least_selling_products()
        self.highest_revenue_products()
        self.lowest_revenue_products()
        self.revenue_contribution()
        self.product_efficiency()
        self.popularity_vs_revenue()
        self.product_ranking()
        print("\nProduct Analysis Completed Successfully.")