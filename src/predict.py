import pandas as pd
import joblib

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

prediction = model.predict(
    sample
)[0]

probability = model.predict_proba(
    sample
)[0][1]

print("\nPrediction Result")
print("------------------")
print("Default Prediction:", prediction)
print("Probability Of Default:", round(probability,4))