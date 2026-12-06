import pandas as pd

df = pd.read_csv(
    "data/customer_data.csv"
)

df["loan_income_ratio"] = (
    df["loan_amount"] /
    df["income"]
)

df["risk_indicator"] = (
    df["existing_loans"] +
    df["delinquencies"]
)

df.to_csv(
    "data/processed_customer_data.csv",
    index=False
)

print("Preprocessing Complete")