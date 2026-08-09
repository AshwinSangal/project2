import os
import pandas as pd

class KPIAnalysis:
    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/csv", exist_ok=True)

    def total_revenue(self):
        return self.df["Revenue"].sum()

    def total_transactions(self):
        if "transaction_id" in self.df.columns:
            return self.df["transaction_id"].nunique()
        return len(self.df)

    def total_quantity(self):
        return self.df["transaction_qty"].sum()

    def average_order_value(self):
        return self.total_revenue() / self.total_transactions()

    def average_unit_price(self):
        return self.df["unit_price"].mean()

    def highest_revenue_product(self):
        revenue = self.df.groupby("product_detail")["Revenue"].sum()
        return revenue.idxmax(), revenue.max()

    def best_store(self):
        store = self.df.groupby("store_location")["Revenue"].sum()
        return store.idxmax(), store.max()

    def best_category(self):
        category = self.df.groupby("product_category")["Revenue"].sum()
        return category.idxmax(), category.max()

    def concentration_ratio(self):
        revenue = (self.df.groupby("product_detail")["Revenue"].sum().sort_values(ascending=False))
        top20 = max(1, int(len(revenue) * 0.20))
        return (revenue.head(top20).sum() / revenue.sum()) * 100

    def product_efficiency(self):
        return self.total_revenue() / self.df["product_detail"].nunique()

    def category_share(self):
        share = self.df.groupby("product_category")["Revenue"].sum()
        return ((share / share.sum()) * 100).round(2)

    def build_table(self):
        product, product_rev = self.highest_revenue_product()
        store, store_rev = self.best_store()
        category, category_rev = self.best_category()
        return pd.DataFrame({
            "Metric": ["Total Revenue","Total Transactions","Total Quantity","Average Order Value","Average Unit Price","Revenue Concentration Ratio","Product Efficiency","Top Product","Top Product Revenue","Best Store","Best Store Revenue","Best Category","Best Category Revenue"],
            "Value": [round(self.total_revenue(), 2),self.total_transactions(),self.total_quantity(),round(self.average_order_value(), 2),round(self.average_unit_price(), 2),round(self.concentration_ratio(), 2),round(self.product_efficiency(), 2),product,round(product_rev, 2),store,round(store_rev, 2),category,round(category_rev, 2)]
        })

    def export_report(self):
        table = self.build_table()
        table.to_csv("outputs/csv/kpi_report.csv", index=False)
        return table

    def display(self):
        table = self.export_report()
        print("=" * 60)
        print("KEY PERFORMANCE INDICATORS")
        print("=" * 60)
        print(table)
        print("\nCategory Revenue Share (%)")
        print(self.category_share())

    def run_analysis(self):
        self.display()
        print("\nKPI Analysis Completed Successfully.")