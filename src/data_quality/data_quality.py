import pandas as pd

def validate_data(df):
    print("\nRunning Data Quality Checks...")

    df_clean = df.copy()

    # ----------------------------
    # Convert types
    # ----------------------------
    df_clean["amount"] = pd.to_numeric(df_clean["amount"], errors="coerce")
    df_clean["timestamp"] = pd.to_datetime(df_clean["timestamp"], errors="coerce")

    # ----------------------------
    # Quality rules
    # ----------------------------
    invalid_amount = df_clean["amount"].isna()
    invalid_date = df_clean["timestamp"].isna()
    null_merchant = df_clean["merchant"].isna()

    # ----------------------------
    # Combine errors
    # ----------------------------
    df_clean["is_invalid"] = invalid_amount | invalid_date

    # ----------------------------
    # Split datasets
    # ----------------------------
    valid_df = df_clean[~df_clean["is_invalid"]]
    invalid_df = df_clean[df_clean["is_invalid"]]

    # ----------------------------
    # Metrics
    # ----------------------------
    total = len(df)
    valid = len(valid_df)
    invalid = len(invalid_df)

    print(f"Total records: {total}")
    print(f"Valid records: {valid}")
    print(f"Invalid records: {invalid}")

    # ----------------------------
    # Save outputs
    # ----------------------------
    valid_df.to_csv("data/clean/clean_transactions.csv", index=False)
    invalid_df.to_csv("data/clean/invalid_transactions.csv", index=False)

    return valid_df