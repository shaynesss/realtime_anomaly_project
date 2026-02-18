import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("data/raw/transactions.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day

map = {
    "SW1A 1AA": 0, 
    "M1 1AE": 1, 
    "B1 1AA": 2, 
    "EH1 1AA": 3, 
    "G1 1AA": 4, 
    "L1 1AA": 5, 
    "LS1 1AA": 6, 
    "NE1 1AA": 7
}

df["encoded_postcode"] = df["postcode"].map(map)

features = ["amount", "encoded_postcode", "hour", "day"]

X = df[features]
y = df["is_anomaly"] 

model = IsolationForest(contamination = 0.16, random_state = 42)
model.fit(X)

joblib.dump(model, "data/processed/isolation_forest_model.pkl")


predictions = model.predict(X)
predictions_binary = [1 if p == -1 else 0 for p in predictions]

from sklearn.metrics import classification_report

print("\nModel Performance:")
print(classification_report(y, predictions_binary))


