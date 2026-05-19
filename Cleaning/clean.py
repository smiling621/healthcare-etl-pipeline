import pandas as pd
def clean_data(df):
    # remove duplicates
    df = df.drop_duplicates()

    # handle missing values
    df = df.dropna()

    print(f"Data cleaned: {df.shape}")
    return df

