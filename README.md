Telecom Customer Churn Prediction Using Machine Learning

A machine learning project to predict customer churn in the telecom industry, enabling data-driven retention strategies.

Author: Shahana Sherin P P
Institution: Techolas Technologies, Calicut

📌 Overview
Customer churn is a major concern for telecom companies, as losing customers directly impacts revenue and long-term growth. This project builds a machine learning model that predicts whether a customer is likely to churn based on their demographic profile, service usage, and billing information — helping telecom providers take early, targeted retention actions.

📂 Dataset

Source: Kaggle – Telecom Customer Churn Dataset
Target Variable: Churn (whether a customer will leave the service or not)

Features Used
CategoryFeaturesDemographicAge, GenderAccount & ServiceTenure, Contract Type, Internet Service, Tech SupportBillingMonthly Charges, Total Charges

🔧 Data Preprocessing

Handling Missing Values — 297 missing values in the Internet Service column were filled with "No Internet" to represent customers without any internet service.
Dropping Irrelevant Features — Columns like Customer ID that don't contribute to prediction were removed to reduce noise and prevent overfitting.
Outlier Treatment — Outliers in Total Charges were capped using the IQR method to preserve data integrity while minimizing distortion.
Encoding Categorical Variables — Features like Gender, Contract Type, Internet Service, Tech Support, and Churn were converted to numerical values using Label Encoding.
Class Imbalance Handling (SMOTE) — The original dataset was heavily imbalanced (883 churned vs. 117 not churned). SMOTE (Synthetic Minority Oversampling Technique) was applied to balance the classes to 883:883.
Train-Test Split — Data was split into training and testing sets to ensure fair evaluation and prevent data leakage.
Feature Scaling — StandardScaler was applied (fit on train data, transform on test data) to normalize numerical features.


📊 Key Visualizations & Insights

Churn by Contract Type: Month-to-Month contracts showed the highest churn (511 customers), while Two-Year contracts had the best retention.
Tech Support vs. Churn: Customers without Tech Support had near-total churn (494/494), making it a critical retention factor.
Internet Service Type: Fiber Optic users showed the highest churn rate (326 churned vs. 69 retained), suggesting potential pricing or service issues.
Monthly Charges: Churned customers were heavily concentrated in the ₹70–120/month range, confirming pricing sensitivity as a major churn driver.
Outlier Analysis: Total Charges showed the widest spread and required IQR-based capping; Age and Tenure distributions were compact and consistent.


🤖 Model Selection
Nine classification models were evaluated using K-Fold Cross Validation:

Logistic Regression
Support Vector Machine (SVM)
Random Forest Classifier
Decision Tree Classifier
K-Nearest Neighbors (KNN)
GaussianNB
Gradient Boosting Classifier
AdaBoost Classifier
XGBoost Classifier

Hyperparameter tuning was performed using GridSearchCV to optimize parameters and reduce overfitting.

🏆 Best Model: Random Forest Classifier
MetricValueCross-Validation Score0.994Training Accuracy99.71%Testing Accuracy98.66%
Classification Report
ClassPrecisionRecallF1-ScoreNo Churn0.911.000.95Churn1.000.980.99

🔍 Key Findings

Contract Type and Internet Service were the strongest predictors of churn, with Month-to-Month and Fiber Optic users at the highest risk.
Absence of Tech Support was strongly correlated with churn, highlighting the importance of service assistance in retention.
Monthly Charges showed a clear upward trend among churned customers, indicating pricing sensitivity as a key factor.


🚀 Future Improvements

Implement real-time churn monitoring with automatic alerts for at-risk customers.
Enrich features with browsing patterns, complaint history, service outage data, and payment delays for deeper insights.
Explore Deep Learning models to capture complex, time-dependent customer behavior patterns.


🛠️ Tech Stack

Language: Python
Libraries: Scikit-learn, XGBoost, imbalanced-learn (SMOTE), Pandas, NumPy, Matplotlib, Seaborn
Tools: GridSearchCV, K-Fold Cross Validation, StandardScaler, Label Encoding


📁 Project Structure
telecom-churn-prediction/
│
├── data/                   # Dataset files
├── notebooks/              # Jupyter notebooks for EDA and modeling
├── models/                 # Saved model files
├── visualizations/         # Charts and plots
├── TELECOM_CUSTOMER_CHURN_PREDICTION_ML.pptx   # Project presentation
└── README.md

📜 License
This project is for educational purposes as part of training at Techolas Technologies, Calicut.
