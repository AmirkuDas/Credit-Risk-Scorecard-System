import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    roc_auc_score
)

df = pd.read_csv(
    "data/processed_customer_data.csv"
)

X = df.drop(
    "default",
    axis=1
)

y = df["default"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LogisticRegression(
    max_iter=500
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

probabilities = model.predict_proba(
    X_test
)[:,1]

accuracy = accuracy_score(
    y_test,
    predictions
)

auc = roc_auc_score(
    y_test,
    probabilities
)

print("\nModel Performance")
print("------------------")
print(f"Accuracy : {accuracy:.4f}")
print(f"AUC      : {auc:.4f}")

joblib.dump(
    model,
    "models/credit_risk_model.pkl"
)

print("\nModel Saved")