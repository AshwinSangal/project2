import pandas as pd
def load_data():
    path = "data/coffee_data.xlsx"
    df = pd.read_excel(path)
    return df