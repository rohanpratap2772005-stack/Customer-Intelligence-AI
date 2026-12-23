# AI-Powered Customer Intelligence & Churn Prediction System

An end-to-end Data Analytics and Machine Learning project that analyses customer behaviour, predicts customer churn, and identifies customers at risk of leaving a business.

## Project Overview

This project uses the IBM Telco Customer Churn dataset containing 7,043 customer records. It combines Python, SQL, Power BI and Machine Learning to transform customer data into actionable business insights.

The application allows users to upload customer data and generate churn predictions, probabilities and risk categories through an interactive Streamlit interface.

## Technologies Used

- **Python:** Pandas, NumPy
- **Database:** MySQL, SQL
- **Data Visualization:** Power BI, Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, Logistic Regression, Random Forest
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Development:** Jupyter Notebook

## Project Features

- Customer data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- SQL-based customer analysis and segmentation
- Interactive Power BI dashboards
- Machine Learning model training and evaluation
- Customer churn probability prediction
- Low, Medium and High Risk customer classification
- REST API using FastAPI
- Interactive Streamlit application
- Downloadable prediction reports

## Machine Learning Model

Two classification algorithms were evaluated:

1. Logistic Regression
2. Random Forest

Logistic Regression was selected based on its overall evaluation results.

| Evaluation Metric | Logistic Regression |
|---|---:|
| Accuracy | 73.81% |
| Precision | 50.43% |
| Recall | 78.34% |
| F1-Score | 61.36% |
| ROC-AUC | 84.13% |

## Dataset

**IBM Telco Customer Churn Dataset**

- Total records: 7,043
- Target variable: Churn
- Customer information includes tenure, contract type, monthly charges, services and payment methods.

## Project Structure

```text
Customer-Intelligence-AI/
│
├── api/
│   └── main.py
│
├── app/
│   └── streamlit_app.py
│
├── models/
│   ├── churn_prediction_model.pkl
│   └── feature_columns.json
│
├── notebooks/
│   └── 04_Churn_Prediction_Model.ipynb
│
├── data/
│   └── processed/
│
├── requirements.txt
└── README.md
```

## How to Run the Application

### 1. Clone the repository

```bash
git clone https://github.com/rohanpratap2772005-stack/Customer-Intelligence-AI.git
```

### 2. Open the project directory

```bash
cd Customer-Intelligence-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI backend

```bash
python -m uvicorn api.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 5. Start the Streamlit application

Open another terminal:

```bash
python -m streamlit run app/streamlit_app.py
```

Application URL:

http://localhost:8501

## Project Objective

The main objective is to demonstrate how data analytics and machine learning can help businesses understand customer behaviour, identify churn risks and support customer retention strategies.

## Author

**Rohan Pratap Singh**

Aspiring Data Analyst | Python | SQL | Excel | Power BI

GitHub: https://github.com/rohanpratap2772005-stack
