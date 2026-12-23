
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from pathlib import Path
import pandas as pd
import joblib
import json

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "models" / "churn_prediction_model.pkl"
FEATURE_PATH = BASE_DIR / "models" / "feature_columns.json"

model = joblib.load(MODEL_PATH)

with open(FEATURE_PATH, "r") as file:
    feature_columns = json.load(file)

app = FastAPI(
    title="Customer Intelligence AI",
    description="AI-Powered Customer Churn Prediction API",
    version="1.0"
)

class PredictionRequest(BaseModel):
    records: List[Dict[str, Any]]

@app.get("/")
def home():
    return {
        "message": "Customer Churn Prediction API is running!"
    }

@app.post("/predict")
def predict(request: PredictionRequest):

    if not request.records:
        raise HTTPException(
            status_code=400,
            detail="No customer records provided."
        )

    # Validate all records
    for i, record in enumerate(request.records):
        missing = [
            col for col in feature_columns
            if col not in record
        ]

        if missing:
            raise HTTPException(
                status_code=400,
                detail=f"Record {i+1} is missing: {missing}"
            )

    # Prepare input data (outside validation loop)
    df = pd.DataFrame(request.records)
    df = df[feature_columns]

    # Generate predictions
    probabilities = model.predict_proba(df)[:, 1]
    predictions = model.predict(df)

    results = []

    for i, (probability, prediction) in enumerate(
        zip(probabilities, predictions)
    ):
        if probability < 0.30:
            risk = "Low Risk"
        elif probability < 0.60:
            risk = "Medium Risk"
        else:
            risk = "High Risk"

        results.append({
            "customer_number": i + 1,
            "churn_probability": round(float(probability), 4),
            "predicted_churn": "Yes" if prediction == 1 else "No",
            "risk_level": risk
        })

    return {
        "total_customers": len(results),
        "predictions": results
    }
