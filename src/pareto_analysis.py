import os
import pandas as pd
import matplotlib.pyplot as plt

class ParetoAnalysis:

    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("outputs/charts", exist_ok=True)
        os.makedirs("outputs/csv", exist_ok=True)

    def prepare_pareto(self):
        pareto = (
            self.df.groupby("product_detail")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )
        pareto.columns = ["Product", "Revenue"]
        pareto["Revenue %"] = (
            pareto["Revenue"] / pareto["Revenue"].sum()
        ) * 100
        pareto["Cumulative Revenue"] = pareto["Revenue"].cumsum()
        pareto["Cumulative %"] = pareto["Revenue %"].cumsum()
        return pareto

    def export_table(self):
        pareto = self.prepare_pareto()
        pareto.to_csv("outputs/csv/pareto_table.csv", index=False)
        print("\nPareto Table Saved.")
        return pareto

    def pareto_chart(self):
        pareto = self.prepare_pareto()
        fig, ax1 = plt.subplots(figsize=(14, 7))
        ax1.bar(pareto["Product"], pareto["Revenue"])
        ax1.set_ylabel("Revenue")
        ax1.set_xticks([])
        ax2 = ax1.twinx()
        ax2.plot(pareto["Cumulative %"],color="red",marker="o")
        ax2.axhline(80,color="green",linestyle="--")
        ax2.set_ylabel("Cumulative %")
        plt.title("Pareto Analysis (80/20 Rule)")
        plt.tight_layout()
        plt.savefig("outputs/charts/pareto_chart.png")
        plt.close()

    def revenue_anchors(self):
        pareto = self.prepare_pareto()
        anchors = pareto[pareto["Cumulative %"] <= 80]
        print("\nRevenue Anchor Products\n")
        print(anchors)
        anchors.to_csv("outputs/csv/revenue_anchors.csv",index=False)
        return anchors

    def long_tail_products(self):
        pareto = self.prepare_pareto()
        long_tail = pareto[pareto["Cumulative %"] > 80]
        print("\nLong Tail Products\n")
        print(long_tail)
        long_tail.to_csv("outputs/csv/long_tail_products.csv",index=False)
        return long_tail

    def revenue_concentration_ratio(self):
        pareto = self.prepare_pareto()
        top20 = max(1, int(len(pareto) * 0.20))
        concentration = (pareto.head(top20)["Revenue"].sum()/ pareto["Revenue"].sum()) * 100
        print(f"\nRevenue Concentration Ratio: {concentration:.2f}%")
        return concentration

    def menu_diversification(self):
        concentration = self.revenue_concentration_ratio()
        print("\nMenu Diversification Assessment")
        if concentration >= 80:
            print("High dependency on few products.")
        elif concentration >= 60:
            print("Moderate revenue concentration.")
        else:
            print("Well diversified menu.")

    def top20_products(self):
        pareto = self.prepare_pareto()
        top = pareto.head(20)
        plt.figure(figsize=(12, 6))
        plt.barh(top["Product"],top["Revenue"])
        plt.title("Top 20 Revenue Products")
        plt.tight_layout()
        plt.savefig("outputs/charts/top20_products.png")
        plt.close()

    def summary(self):
        pareto = self.prepare_pareto()
        print("=" * 60)
        print("PARETO SUMMARY")
        print("=" * 60)
        print(f"Total Products : {len(pareto)}")
        print(f"Total Revenue  : {pareto['Revenue'].sum():.2f}")
        print(f"Top Product    : {pareto.iloc[0]['Product']}")

    def run_analysis(self):
        print("=" * 60)
        print("PARETO ANALYSIS")
        print("=" * 60)
        self.summary()
        self.export_table()
        self.pareto_chart()
        self.revenue_anchors()
        self.long_tail_products()
        self.revenue_concentration_ratio()
        self.menu_diversification()
        self.top20_products()
        print("\nPareto Analysis Completed Successfully.")