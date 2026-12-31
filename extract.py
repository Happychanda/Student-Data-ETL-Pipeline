import pandas as pd

def extract_data():
    df = pd.read_csv("data/students.csv")

    print("Data extracted successfully")
    print(df)

    return df