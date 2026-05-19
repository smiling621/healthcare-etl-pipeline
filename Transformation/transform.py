from sqlalchemy import create_engine

def save_final(df, db_path):
    print("Saving to FINAL layer...")

    engine = create_engine(f"sqlite:///{db_path}")

    df.to_sql(
        "healthcare_final",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded into FINAL database layer")