import pandas as pd
import numpy as np

np.random.seed(42)

n = 5000

age = np.random.randint(21, 65, n)

income = np.random.randint(
    20000,
    150000,
    n
)

loan_amount = np.random.randint(
    50000,
    1000000,
    n
)

credit_score = np.random.randint(
    300,
    850,
    n
)

employment_years = np.random.randint(
    0,
    30,
    n
)

existing_loans = np.random.randint(
    0,
    6,
    n
)

delinquencies = np.random.randint(
    0,
    5,
    n
)

default = (
    (credit_score < 600) |
    (delinquencies >= 3) |
    (existing_loans >= 4)
).astype(int)

df = pd.DataFrame({
    "age": age,
    "income": income,
    "loan_amount": loan_amount,
    "credit_score": credit_score,
    "employment_years": employment_years,
    "existing_loans": existing_loans,
    "delinquencies": delinquencies,
    "default": default
})

df.to_csv(
    "data/customer_data.csv",
    index=False
)

print("Dataset Generated Successfully")
print(df.head())