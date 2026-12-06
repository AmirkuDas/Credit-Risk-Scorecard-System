import pandas as pd
import joblib

from scorecard import (
    generate_credit_score,
    risk_band,
    loan_decision
)

model = joblib.load(
    "models/credit_risk_model.pkl"
)

sample = pd.DataFrame([
    {
        "age": 35,
        "income": 80000,
        "loan_amount": 200000,
        "credit_score": 720,
        "employment_years": 8,
        "existing_loans": 1,
        "delinquencies": 0,
        "loan_income_ratio": 2.5,
        "risk_indicator": 1
    }
])

pd_value = model.predict_proba(
    sample
)[0][1]

score = generate_credit_score(
    pd_value
)

band = risk_band(
    pd_value
)

decision = loan_decision(
    pd_value
)

print()

print("Probability Of Default :", round(pd_value,4))
print("Credit Score           :", score)
print("Risk Band              :", band)
print("Decision               :", decision)