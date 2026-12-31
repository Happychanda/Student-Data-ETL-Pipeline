from sqlalchemy import create_engine

def load_data(df):

    engine = create_engine(
        "postgresql+psycopg2://postgres:22612261@localhost:5433/student_db"
    )

    df.to_sql(
        "students",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print("Data loaded into PostgreSQL successfully")