from fastapi import FastAPI

import pandas as pd
import joblib

import sys
sys.path.append("src")

from scorecard import (
    generate_credit_score,
    risk_band,
    loan_decision
)

app = FastAPI()

model = joblib.load(
    "models/credit_risk_model.pkl"
)


@app.get("/")
def home():

    return {
        "message": "Credit Risk Scorecard API"
    }


@app.get("/health")
def health():

    return {
        "status": "Running"
    }


@app.post("/predict")
def predict():

    sample = pd.DataFrame([
        {
            "age":35,
            "income":80000,
            "loan_amount":200000,
            "credit_score":720,
            "employment_years":8,
            "existing_loans":1,
            "delinquencies":0,
            "loan_income_ratio":2.5,
            "risk_indicator":1
        }
    ])

    pd_value = model.predict_proba(
        sample
    )[0][1]

    return {

        "probability_of_default":
            round(pd_value,4),

        "credit_score":
            generate_credit_score(pd_value),

        "risk_band":
            risk_band(pd_value),

        "decision":
            loan_decision(pd_value)
    }