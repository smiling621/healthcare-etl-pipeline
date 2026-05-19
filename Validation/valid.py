def validate_data(df):
    print("Running data validation...")

    # Check missing values
    if df.isnull().sum().sum() > 0:
        print("Warning: Missing values found")

    # Check duplicates
    if df.duplicated().sum() > 0:
        print("Warning: Duplicates found")

    # Check empty dataframe
    if df.shape[0] == 0:
        raise ValueError("Dataframe is empty!")

    # Check required column
    required_cols = ["Medical_Condition", "Billing_Amount"]

    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    print("Validation completed successfully ")

    return True