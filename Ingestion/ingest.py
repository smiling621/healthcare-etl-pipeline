import pandas as pd

def load_data(path):
    df = pd.read_json(path)
    print(f"Data loaded: {df.shape}")
    return df

df = load_data("data/raw/healthcare_dataset.json")