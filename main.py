from src.data_loader import load_data
from src.preprocessing import DataPreprocessor
from src.eda import EDA
from src.product_analysis import ProductAnalysis
from src.revenue_analysis import RevenueAnalysis
from src.category_analysis import CategoryAnalysis
from src.pareto_analysis import ParetoAnalysis
from src.kpi import KPIAnalysis
from src.visualization import Visualization

def print_header():
    print("\n")
    print("=" * 90)
    print(" AFFICIONADO COFFEE ROASTERS ".center(90))
    print(" PRODUCT OPTIMIZATION & REVENUE CONTRIBUTION ANALYSIS ".center(90))
    print("=" * 90)

def main():
    print_header()
    print("\n[1/9] Loading Dataset...")
    df = load_data()
    print("Dataset Loaded Successfully.")
    print(f"Rows : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")


    print("\n[2/9] Running Data Preprocessing...")
    processor = DataPreprocessor(df)
    clean_df = processor.preprocess()
    print("Data Cleaning Completed.")

    print("\n[3/9] Running Exploratory Data Analysis...")
    eda = EDA(clean_df)
    eda.perform_eda()
    print("EDA Completed Successfully.")

    print("\n[4/9] Running Product Analysis...")
    product = ProductAnalysis(clean_df)
    product.run_analysis()
    print("Product Analysis Completed.")

    print("\n[5/9] Running Revenue Analysis...")
    revenue = RevenueAnalysis(clean_df)
    revenue.run_analysis()
    print("Revenue Analysis Completed.")

    print("\n[6/9] Running Category Analysis...")
    category = CategoryAnalysis(clean_df)
    category.run_analysis()
    print("Category Analysis Completed.")
    
    print("\n[7/9] Running Pareto Analysis...")
    pareto = ParetoAnalysis(clean_df)
    pareto.run_analysis()
    print("Pareto Analysis Completed.")
    
    print("\n[8/9] Generating KPIs...")
    kpi = KPIAnalysis(clean_df)
    kpi.run_analysis()
    print("KPI Report Generated.")
    
    print("\n[9/9] Generating Interactive Visualizations...")
    visual = Visualization(clean_df)
    visual.run_part1()
    visual.run_part2()
    visual.run_part3()
    print("Visualizations Generated Successfully.")
    
    print("\n")
    print("=" * 90)
    print(" PROJECT EXECUTION COMPLETED SUCCESSFULLY ".center(90))
    print("=" * 90)
    print("\nGenerated Reports")
    print("------------------------------")
    print("outputs/charts/")
    print("outputs/csv/")
    print("Interactive Plotly HTML Charts")
    print("KPI Report")
    print("Product Reports")
    print("Revenue Reports")
    print("Pareto Reports")
    print("\nNext Step")
    print("Run Streamlit Dashboard")
    print("streamlit run streamlit/app.py")

if __name__ == "__main__":
    main()