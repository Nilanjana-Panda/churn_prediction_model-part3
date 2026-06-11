# Customer Churn Prediction

## Project Overview

This project develops a machine learning solution to predict whether a customer is likely to churn within the next 60 days.

The primary objective is to identify at-risk customers early so that targeted retention strategies can be implemented before customer attrition occurs.

The project follows a complete end-to-end machine learning workflow, including:

* Data preparation
* Leakage prevention
* Feature engineering
* Feature encoding
* Model training
* Model evaluation
* Error analysis
* Feature importance analysis
* Model saving and documentation

---

## Dataset

### Dataset Used

* 'rfm_modeling_snapshot.csv'

### Target Variable

* 'churn_next_60d'

The dataset contains customer-level information including:

* Demographics
* Purchase behavior
* Product return behavior
* Customer support interactions
* Website engagement metrics
* Marketing engagement metrics
* Loyalty program information

To prevent target leakage, only information available on or before the customer snapshot date was used for model training.

---

## Feature Engineering and Encoding

Categorical variables were processed using a Scikit-Learn preprocessing pipeline consisting of:

* OneHotEncoder
* ColumnTransformer

The preprocessing pipeline was integrated directly into the final machine learning workflow, ensuring that identical feature transformations are applied during training, validation, testing and future deployment.

This approach improves reproducibility and simplifies production deployment.

---

## Models Evaluated

### Baseline Model

* Logistic Regression Pipeline

  * OneHotEncoder
  * Logistic Regression

### Advanced Model

* Random Forest Pipeline

  * OneHotEncoder
  * Random Forest Classifier

Models were evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

After comparing validation performance, the Logistic Regression Pipeline was selected as the final model due to its strong predictive performance, interpretability and deployment simplicity.

---

## Final Model Performance

### Test Results

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 80.95% |
| Precision | 82.50% |
| Recall    | 78.57% |
| F1 Score  | 80.49% |
| ROC-AUC   | 88.56% |

### Selected Classification Threshold

* 0.50

Customers with predicted churn probabilities greater than or equal to 0.50 are classified as churners.

---

## Key Business Insights

Feature importance analysis identified several important drivers of customer churn:

1. 'return_rate_180d'
2. 'negative_ticket_rate_90d'
3. 'acquisition_channel_Organic'
4. 'preferred_category_Fragrance'
5. 'avg_discount_pct_180d'

The results indicate that customer satisfaction, support experience, loyalty characteristics and purchasing behavior are important predictors of churn risk.

These insights can support proactive retention strategies and customer engagement initiatives.

---

## Repository Structure

churn-prediction-model/
│
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── orders.csv
│   │   ├── support_tickets.csv
│   │   ├── web_events_snapshot.csv
│   │   ├── churn_labels.csv
│   │   ├── intervention_history.csv
│   │   └── rfm_modeling_snapshot.csv
│   │
│   └── processed/
│       ├── modeling_dataset.csv
│       ├── train.csv
│       ├── validation.csv
│       └── test.csv
│
├── notebooks/
│   └── churn_model.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── feature_prep.py
│   ├── train.py
│   ├── evaluate.py
│   └── explain.py
│
├── models/
│   └── model.pkl
│
├── outputs/
│   ├── charts/
│   └── tables/
│
├── reports/
│   ├── ERROR_ANALYSIS.md
│   └── MODEL_CARD.md
│
├── docs/
│   ├── DATA_DICTIONARY.md
│   └── PROJECT_STATEMENT.md
│
├── metrics.json
├── main.py
├── requirements.txt
├── README.md
└── .gitignore


---

## Installation

Clone the repository:

git clone <repository-url>
cd churn-prediction-model


Install dependencies:


pip install -r requirements.txt


---

## Running the Project

Execute the notebook:

jupyter notebook notebooks/churn_model.ipynb


Alternatively:


python main.py


---

## Saved Artifacts

### Model


models/model.pkl


The saved artifact contains the complete Scikit-Learn Pipeline:

* OneHotEncoder
* ColumnTransformer
* Logistic Regression

Load the model using:


import joblib

model = joblib.load("models/model.pkl")


Because preprocessing is included inside the pipeline, new customer records can be scored without performing manual feature encoding.

---

### Metrics


metrics.json


Contains:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC
* Confusion Matrix
* Selected Threshold

---

## Additional Documentation

### Error Analysis

'reports/ERROR_ANALYSIS.md'

Contains:

* False positive analysis
* False negative analysis
* Customer example review
* Business impact assessment
* Recommendations for improvement

### Model Card

'reports/MODEL_CARD.md'

Contains:

* Intended use
* Data used
* Model approach
* Performance
* Limitations
* Ethical risks
* Monitoring requirements
* Responsible use guidance

---

## Conclusion

The final Logistic Regression Pipeline achieved strong predictive performance while maintaining interpretability, reproducibility and deployment readiness.

The integrated preprocessing workflow ensures consistent feature transformations across training and production environments, making the solution suitable for future deployment as a customer churn scoring service.

