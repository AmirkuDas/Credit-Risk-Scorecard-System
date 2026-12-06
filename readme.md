Credit Risk Scorecard & Loan Decision Engine
Overview
This project is an end-to-end Credit Risk Scorecard and Loan Decision Engine developed using Python, FastAPI, Scikit-Learn, SQLite, Pandas, and NumPy.

The system evaluates a loan applicant's creditworthiness by estimating the Probability of Default (PD), generating a credit score, classifying the applicant into a risk category, and producing a lending decision.

The project simulates a simplified banking credit risk assessment process similar to those used in loan origination and credit decisioning systems.

Business Problem
Financial institutions need to assess the risk associated with approving loan applications.

The key questions are:

What is the likelihood that the customer will default?
What risk category does the customer belong to?
Should the loan be approved or rejected?
This project automates the decision-making process using data-driven credit risk assessment techniques.

Features
Synthetic banking customer data generation
Data preprocessing and feature engineering
Logistic Regression credit risk model
Probability of Default (PD) prediction
Credit score generation
Risk band classification
Loan approval decision engine
SQLite database integration
REST APIs using FastAPI
Interactive Swagger API documentation
Technology Stack
Programming Language
Python
Data Processing
Pandas
NumPy
Machine Learning
Scikit-Learn
Logistic Regression
API Development
FastAPI
Uvicorn
Database
SQLite
SQLAlchemy
Model Persistence
Joblib
Project Architecture
Customer Data
      |
      v
Data Preprocessing
      |
      v
Feature Engineering
      |
      v
Model Training
      |
      v
Probability of Default (PD)
      |
      v
Credit Score Generation
      |
      v
Risk Band Classification
      |
      v
Loan Decision Engine
      |
      v
REST API Response
Project Structure
Credit-Risk-Scorecard-System/
│
├── api/
│   └── main.py
│
├── data/
│   ├── customer_data.csv
│   └── processed_customer_data.csv
│
├── database/
│   └── credit_risk.db
│
├── models/
│   └── credit_risk_model.pkl
│
├── reports/
│
├── src/
│   ├── data_generator.py
│   ├── preprocess.py
│   ├── train_model.py
│   ├── predict.py
│   ├── scorecard.py
│   └── database.py
│
├── requirements.txt
├── README.md
└── .gitignore
Dataset Features
Feature	Description
age	Customer age
income	Annual income
loan_amount	Requested loan amount
credit_score	Existing credit score
employment_years	Years of employment
existing_loans	Number of active loans
delinquencies	Number of missed payments
default	Target variable
Feature Engineering
Loan Income Ratio
loan_amount / income
Measures repayment burden compared to income.

Risk Indicator
existing_loans + delinquencies
Provides a simple risk measurement based on customer liabilities and repayment history.

Credit Risk Model
The project uses Logistic Regression to estimate the Probability of Default.

Reasons for selection:

Interpretable model
Produces probability output
Commonly used in credit risk modeling
Easy to explain in interviews and banking use cases
Credit Score Calculation
After obtaining the Probability of Default (PD), a credit score is generated.

Formula:

Credit Score = 850 - (PD × 550)
Score Range:

300 – 850
Higher score indicates lower credit risk.

Risk Band Logic
Low Risk
PD < 10%
Medium Risk
10% <= PD < 25%
High Risk
PD >= 25%
Lending Decision Rules
Approved
PD < 25%
Rejected
PD >= 25%
Running the Project
Clone Repository
git clone https://github.com/yourusername/Credit-Risk-Scorecard-System.git

cd Credit-Risk-Scorecard-System
Create Virtual Environment
python -m venv venv
Activate Virtual Environment
Windows:

venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
Generate Dataset
python src\data_generator.py
Preprocess Data
python src\preprocess.py
Train Model
python src\train_model.py
Run Prediction Script
python src\predict.py
Start FastAPI Server
uvicorn api.main:app --reload
Swagger Documentation
Open:

http://127.0.0.1:8000/docs
Sample API Response
{
    "probability_of_default": 0.08,
    "credit_score": 806,
    "risk_band": "Low Risk",
    "decision": "Approved"
}
Future Enhancements
Weight of Evidence (WOE)
Information Value (IV)
Real banking datasets
Bureau score integration
Rule-based decision engine
Dashboard visualization
Model monitoring
Docker deployment
Cloud deployment
Key Learnings
Credit risk fundamentals
Probability of Default (PD)
Scorecard-based decisioning
Feature engineering
Logistic Regression
REST API development
SQLite integration
End-to-end machine learning workflows
Author
Amit Kumar Das

PowerCurve Developer | Banking & Financial Services | Credit Risk Decisioning