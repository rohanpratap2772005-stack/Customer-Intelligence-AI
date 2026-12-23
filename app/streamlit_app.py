
import streamlit as st
import pandas as pd
import requests
import json
from pathlib import Path

st.set_page_config(
    page_title="Customer Intelligence AI",
    page_icon="📊",
    layout="wide"
)

st.title("Customer Intelligence AI")
st.subheader("AI-Powered Customer Churn Prediction")

st.write(
    "Upload customer data to predict churn probability "
    "and identify high-risk customers."
)

BASE_DIR = Path(__file__).resolve().parents[1]

FEATURE_PATH = BASE_DIR / "models" / "feature_columns.json"

with open(FEATURE_PATH, "r") as file:
    feature_columns = json.load(file)

API_URL = "http://127.0.0.1:8000/predict"

uploaded_file = st.file_uploader(
    "Upload Customer CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.write("### Uploaded Customer Data")
    st.dataframe(df.head())

    missing_columns = [
        col for col in feature_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Missing columns: {missing_columns}")

    else:

        if st.button("Predict Customer Churn"):

            with st.spinner("Generating AI predictions..."):

                customer_ids = (
                    df["customerID"]
                    if "customerID" in df.columns
                    else pd.Series(range(1, len(df) + 1))
                )

                X = df[feature_columns]

                records = json.loads(
                    X.to_json(orient="records")
                )

                try:
                    response = requests.post(
                        API_URL,
                        json={"records": records},
                        timeout=120
                    )

                    response.raise_for_status()

                    predictions = response.json()["predictions"]

                    results_df = pd.DataFrame(predictions)

                    results_df.insert(
                        0,
                        "customerID",
                        customer_ids.values
                    )

                    results_df["churn_probability"] *= 100

                    st.success("Predictions generated successfully!")

                    st.write("### Prediction Results")
                    st.dataframe(results_df)

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Total Customers",
                        len(results_df)
                    )

                    col2.metric(
                        "Predicted Churn",
                        (results_df["predicted_churn"] == "Yes").sum()
                    )

                    col3.metric(
                        "High Risk Customers",
                        (results_df["risk_level"] == "High Risk").sum()
                    )

                    csv = results_df.to_csv(index=False)

                    st.download_button(
                        "Download Prediction Report",
                        csv,
                        "customer_churn_ai_predictions.csv",
                        "text/csv"
                    )

                except requests.exceptions.RequestException as e:
                    st.error(f"API connection error: {e}")
