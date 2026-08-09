import pandas as pd
import numpy as np
import os

class DataPreprocessor:
    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def dataset_info(self):
        print("=" * 60)
        print("DATASET INFORMATION")
        print("=" * 60)
        print("\nShape of Dataset:")
        print(self.df.shape)
        print("\nColumn Names:")
        print(self.df.columns.tolist())
        print("\nData Types:")
        print(self.df.dtypes)
        print("\nFirst Five Rows:")
        print(self.df.head())

    def check_missing_values(self):
        print("\n" + "=" * 60)
        print("MISSING VALUES")
        print("=" * 60)
        missing = self.df.isnull().sum()
        print(missing)
        return missing

    def remove_duplicates(self):
        before = len(self.df)
        self.df.drop_duplicates(inplace=True)
        after = len(self.df)
        print("\nDuplicates Removed :", before - after)

    def convert_datatypes(self):
        numeric_columns = ["transaction_qty","unit_price","Balance"]
        
        for column in numeric_columns:
            if column in self.df.columns:
                self.df[column] = pd.to_numeric(self.df[column],errors="coerce")
        print("\nNumeric Columns Converted.")

    def validate_quantity(self):
        if "transaction_qty" in self.df.columns:
            invalid = self.df[self.df["transaction_qty"] <= 0]
            print("\nInvalid Quantity Records :", len(invalid))
            self.df = self.df[self.df["transaction_qty"] > 0]
            
    def validate_price(self):
        if "unit_price" in self.df.columns:
            invalid = self.df[self.df["unit_price"] <= 0]
            print("Invalid Price Records :", len(invalid))
            self.df = self.df[self.df["unit_price"] > 0]

    def calculate_revenue(self):
        self.df["Revenue"] = (self.df["transaction_qty"]*self.df["unit_price"])
        print("\nRevenue Column Created Successfully.")
        
    def validate_revenue(self):
        negative = self.df[self.df["Revenue"] < 0]
        print("Negative Revenue Records :", len(negative))

    def summary_statistics(self):
        print("\n" + "=" * 60)
        print("SUMMARY STATISTICS")
        print("=" * 60)
        print(self.df.describe(include="all"))

    def save_clean_data(self):
        os.makedirs("outputs/csv", exist_ok=True)
        path = "outputs/csv/cleaned_data.csv"
        self.df.to_csv(path, index=False)
        print("\nCleaned Data Saved Successfully.")
        print(path)

    def get_dataframe(self):
        return self.df

    def preprocess(self):
        self.dataset_info()
        self.check_missing_values()
        self.remove_duplicates()
        self.convert_datatypes()
        self.validate_quantity()
        self.validate_price()
        self.calculate_revenue()
        self.validate_revenue()
        self.summary_statistics()
        self.save_clean_data()
        return self.df