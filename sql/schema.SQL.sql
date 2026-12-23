CREATE DATABASE customer_intelligence;
USE customer_intelligence;
CREATE TABLE customers (
    customerID VARCHAR(30) PRIMARY KEY,
    
    gender VARCHAR(20),
    
    SeniorCitizen TINYINT,
    
    Partner VARCHAR(10),
    
    Dependents VARCHAR(10),
    
    tenure INT,
    
    PhoneService VARCHAR(10),
    
    MultipleLines VARCHAR(30),
    
    InternetService VARCHAR(30),
    
    OnlineSecurity VARCHAR(30),
    
    OnlineBackup VARCHAR(30),
    
    DeviceProtection VARCHAR(30),
    
    TechSupport VARCHAR(30),
    
    StreamingTV VARCHAR(30),
    
    StreamingMovies VARCHAR(30),
    
    Contract VARCHAR(30),
    
    PaperlessBilling VARCHAR(10),
    
    PaymentMethod VARCHAR(60),
    
    MonthlyCharges DECIMAL(10,2),
    
    TotalCharges DECIMAL(10,2),
    
    Churn VARCHAR(10)
    
);