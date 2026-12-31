from extract import extract_data
from transform import transform_data
from load import load_data

def main():

    # Extract
    df = extract_data()

    # Transform
    clean_df = transform_data(df)

    # Load
    load_data(clean_df)

    print("ETL Pipeline Completed!")

if __name__ == "__main__":
    main()