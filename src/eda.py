import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class EDA:
    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/charts", exist_ok=True)
        plt.style.use("ggplot")

    def dataset_overview(self):
        print("=" * 60)
        print("DATASET OVERVIEW")
        print("=" * 60)
        print("\nShape")
        print(self.df.shape)
        print("\nColumns")
        print(self.df.columns.tolist())
        print("\nData Types")
        print(self.df.dtypes)

    def revenue_statistics(self):
        print("\nRevenue Statistics")
        print(self.df["Revenue"].describe())

    def quantity_statistics(self):
        print("\nQuantity Statistics")
        print(self.df["transaction_qty"].describe())

    def revenue_distribution(self):
        plt.figure(figsize=(10,6))
        plt.hist(self.df["Revenue"],bins=30)
        plt.title("Revenue Distribution")
        plt.xlabel("Revenue")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig("outputs/charts/revenue_distribution.png")
        plt.close()

    def quantity_distribution(self):
        plt.figure(figsize=(10,6))
        plt.hist(self.df["transaction_qty"],bins=25)
        plt.title("Transaction Quantity Distribution")
        plt.xlabel("Quantity")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig("outputs/charts/quantity_distribution.png")
        plt.close()

    def category_distribution(self):
        plt.figure(figsize=(10,6))
        self.df["product_category"].value_counts().plot(kind="bar")
        plt.title("Product Category Count")
        plt.xlabel("Category")
        plt.ylabel("Products")
        plt.tight_layout()
        plt.savefig("outputs/charts/category_distribution.png")
        plt.close()

    def store_sales(self):
        revenue = self.df.groupby("store_location")["Revenue"].sum().sort_values()
        plt.figure(figsize=(10,6))
        revenue.plot(kind="barh")
        plt.title("Revenue by Store")
        plt.xlabel("Revenue")
        plt.tight_layout()
        plt.savefig("outputs/charts/store_revenue.png")
        plt.close()

    def correlation_matrix(self):
        numeric = self.df.select_dtypes(include=["number"])
        plt.figure(figsize=(8,6))
        sns.heatmap(numeric.corr(),annot=True,cmap="coolwarm")
        plt.title("Correlation Matrix")
        plt.tight_layout()
        plt.savefig("outputs/charts/correlation_matrix.png")
        plt.close()

    def product_type_distribution(self):
        product = self.df["product_type"].value_counts().head(15)
        plt.figure(figsize=(12,6))
        product.plot(kind="bar")
        plt.title("Top Product Types")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig("outputs/charts/product_type_distribution.png")
        plt.close()

    def revenue_boxplot(self):
        plt.figure(figsize=(8,5))
        sns.boxplot(x=self.df["Revenue"])
        plt.title("Revenue Boxplot")
        plt.tight_layout()
        plt.savefig("outputs/charts/revenue_boxplot.png")
        plt.close()

    def missing_heatmap(self):
        plt.figure(figsize=(12,5))
        sns.heatmap(self.df.isnull(),cbar=False)
        plt.title("Missing Values")
        plt.tight_layout()
        plt.savefig("outputs/charts/missing_values.png")
        plt.close()

    def perform_eda(self):
        self.dataset_overview()
        self.revenue_statistics()
        self.quantity_statistics()
        self.revenue_distribution()
        self.quantity_distribution()
        self.category_distribution()
        self.store_sales()
        self.correlation_matrix()
        self.product_type_distribution()
        self.revenue_boxplot()
        self.missing_heatmap()
        print("\nEDA Completed Successfully.")