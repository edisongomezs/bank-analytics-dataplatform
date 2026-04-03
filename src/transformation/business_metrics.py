import pandas as pd

def generate_kpis(fact_df):

    print("\nGenerating Business KPIs...")

    df = fact_df.copy()

    # ----------------------------
    # INCOME vs EXPENSE
    # ----------------------------
    df["type"] = df["amount"].apply(lambda x: "INCOME" if x > 0 else "EXPENSE")

    total_income = df[df["type"] == "INCOME"]["amount"].sum()
    total_expense = df[df["type"] == "EXPENSE"]["amount"].sum()

    # ----------------------------
    # BALANCE
    # ----------------------------
    balance = total_income + total_expense

    # ----------------------------
    # TRANSACTIONS COUNT
    # ----------------------------
    total_transactions = len(df)

    # ----------------------------
    # KPIs DataFrame
    # ----------------------------
    kpis = pd.DataFrame({
        "metric": [
            "total_income",
            "total_expense",
            "balance",
            "total_transactions"
        ],
        "value": [
            total_income,
            total_expense,
            balance,
            total_transactions
        ]
    })

    # ----------------------------
    # SAVE
    # ----------------------------
    kpis.to_csv("data/business/kpis.csv", index=False)

    print("KPIs generated successfully")

    return kpis