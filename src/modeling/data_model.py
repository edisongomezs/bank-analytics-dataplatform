import pandas as pd

def build_star_schema(df):

    print("\nBuilding Data Model (Star Schema)...")

    df_model = df.copy()

    # ----------------------------
    # DIM ACCOUNT
    # ----------------------------
    dim_account = (
        df_model[["account_id"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    # ----------------------------
    # DIM DATE (FULL RANGE - CORRECT)
    # ----------------------------
    date_range = pd.date_range(
        start=df_model["timestamp"].min(),
        end=df_model["timestamp"].max()
    )

    dim_date = pd.DataFrame({
        "date": date_range
    })

    dim_date["year"] = dim_date["date"].dt.year
    dim_date["month"] = dim_date["date"].dt.month
    dim_date["day"] = dim_date["date"].dt.day

    # ----------------------------
    # DIM TRANSACTION TYPE
    # ----------------------------
    dim_txn_type = (
        df_model[["description"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    # ----------------------------
    # FACT TABLE
    # ----------------------------
    fact_transactions = df_model[[
        "transaction_id",
        "account_id",
        "timestamp",
        "amount",
        "description",
        "status"
    ]].copy()

    # 🔥 IMPORTANTE: crear columna date en fact
    fact_transactions["date"] = fact_transactions["timestamp"].dt.floor("D")

    # ----------------------------
    # SAVE FILES
    # ----------------------------
    dim_account.to_csv("data/business/dim_account.csv", index=False)
    dim_date.to_csv("data/business/dim_date.csv", index=False)
    dim_txn_type.to_csv("data/business/dim_transaction_type.csv", index=False)
    fact_transactions.to_csv("data/business/fact_transactions.csv", index=False)

    print("Star schema generated successfully")

    return fact_transactions