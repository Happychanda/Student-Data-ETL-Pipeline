
import pandas as pd

def transform_data(df):

    # Make an independent copy
    df = df.copy()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Clean student names
    df["student_name"] = (
        df["student_name"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    # Clean city names
    df["city"] = (
        df["city"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    # Clean email
    df["email"] = (
        df["email"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # Convert marks into numeric
    df["marks"] = pd.to_numeric(
        df["marks"], errors="coerce"
    )

    # Invalid marks become missing
    df.loc[~df["marks"].between(0, 100), "marks"] = None

    # Convert age into numeric
    df["age"] = pd.to_numeric(
        df["age"], errors="coerce"
    )

    df.loc[~df["age"].between(16, 100), "age"] = None

    # Convert attendance into numeric
    df["attendance_pct"] = pd.to_numeric(
        df["attendance_pct"], errors="coerce"
    )

    df.loc[
        ~df["attendance_pct"].between(0, 100),
        "attendance_pct"
    ] = None

    # Clean gender
    df["gender"] = (
        df["gender"].astype("string").str.strip().str.title()
    )

    # Clean course
    df["course"] = (
        df["course"].astype("string").str.strip().str.upper()
    )

    # Clean department
    df["department"] = (
        df["department"].astype("string").str.strip().str.title()
    )

    # Convert semester
    df["semester"] = pd.to_numeric(
        df["semester"], errors="coerce"
    )

    df.loc[~df["semester"].between(1, 8), "semester"] = None

    # Add result column based on valid marks
    df["result"] = df["marks"].apply(
        lambda x: "Pass" if pd.notna(x) and x >= 40
        else "Fail" if pd.notna(x)
        else "Unknown"
    )

    print("Data transformed successfully")
    print("Clean rows:", len(df))
    print("Missing values:")
    print(df.isnull().sum())

    return df

