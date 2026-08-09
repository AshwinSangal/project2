import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class RevenueAnalysis:

    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/charts", exist_ok=True)
        os.makedirs("outputs/csv", exist_ok=True)

    def total_revenue(self):
        revenue = self.df["Revenue"].sum()
        print(f"\nTotal Revenue\n${revenue:,.2f}")
        return revenue

    def revenue_by_category(self):
        category = (
            self.df.groupby("product_category")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        print("\nRevenue by Category")
        print(category)

        category.to_csv("outputs/csv/revenue_by_category.csv")

        plt.figure(figsize=(10, 6))
        sns.barplot(x=category.values, y=category.index)
        plt.title("Revenue by Product Category")
        plt.xlabel("Revenue")
        plt.tight_layout()
        plt.savefig("outputs/charts/revenue_by_category.png")
        plt.close()

        return category

    def revenue_by_product_type(self):
        product = (
            self.df.groupby("product_type")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        product.to_csv("outputs/csv/revenue_by_product_type.csv")

        plt.figure(figsize=(12, 6))
        sns.barplot(x=product.values, y=product.index)
        plt.title("Revenue by Product Type")
        plt.xlabel("Revenue")
        plt.tight_layout()
        plt.savefig("outputs/charts/revenue_by_product_type.png")
        plt.close()

        return product

    def revenue_by_store(self):
        store = (
            self.df.groupby("store_location")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        store.to_csv("outputs/csv/revenue_by_store.csv")

        plt.figure(figsize=(10, 5))
        sns.barplot(x=store.index, y=store.values)
        plt.title("Revenue by Store")
        plt.ylabel("Revenue")
        plt.xticks(rotation=20)
        plt.tight_layout()
        plt.savefig("outputs/charts/revenue_by_store.png")
        plt.close()

        return store

    def category_revenue_share(self):
        category = self.revenue_by_category()

        share = ((category / category.sum()) * 100).round(2)

        print("\nCategory Revenue Share (%)")
        print(share)

        share.to_csv("outputs/csv/category_revenue_share.csv")

        plt.figure(figsize=(8, 8))
        plt.pie(
            share,
            labels=share.index,
            autopct="%1.1f%%"
        )
        plt.title("Category Revenue Share")
        plt.savefig("outputs/charts/category_revenue_share.png")
        plt.close()

        return share

    def revenue_concentration(self):
        revenue = (
            self.df.groupby("product_detail")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        revenue_df = revenue.reset_index()
        revenue_df.columns = ["Product", "Revenue"]

        revenue_df["Cumulative Revenue"] = revenue_df["Revenue"].cumsum()
        revenue_df["Cumulative %"] = (
            revenue_df["Cumulative Revenue"] / revenue_df["Revenue"].sum()
        ) * 100

        revenue_df.to_csv(
            "outputs/csv/revenue_concentration.csv",
            index=False
        )

        plt.figure(figsize=(12, 6))
        plt.plot(revenue_df["Cumulative %"], marker="o")
        plt.axhline(80, color="red", linestyle="--")
        plt.title("Revenue Concentration")
        plt.ylabel("Cumulative Revenue %")
        plt.xlabel("Products")
        plt.tight_layout()
        plt.savefig("outputs/charts/revenue_concentration.png")
        plt.close()

        return revenue_df

    def revenue_statistics(self):
        print("\nRevenue Statistics")
        print(self.df["Revenue"].describe())

    def top_revenue_products(self):
        revenue = (
            self.df.groupby("product_detail")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(15)
        )

        plt.figure(figsize=(12, 6))
        sns.barplot(x=revenue.values, y=revenue.index)
        plt.title("Top Revenue Products")
        plt.xlabel("Revenue")
        plt.tight_layout()
        plt.savefig("outputs/charts/top_revenue_products.png")
        plt.close()

    def run_analysis(self):
        print("=" * 60)
        print("REVENUE ANALYSIS")
        print("=" * 60)

        self.total_revenue()
        self.revenue_statistics()
        self.revenue_by_category()
        self.revenue_by_product_type()
        self.revenue_by_store()
        self.category_revenue_share()
        self.revenue_concentration()
        self.top_revenue_products()

        print("\nRevenue Analysis Completed Successfully.")