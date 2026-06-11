# Model Card

## Model Name

Customer Churn Prediction Pipeline

---

## Intended Use

This model predicts whether a customer is likely to churn within the next 60 days.

The model is intended to support customer retention initiatives by helping business teams identify customers who may benefit from proactive engagement, targeted offers or additional support.

Potential use cases include:

* Customer retention campaigns
* Churn risk monitoring
* Customer success prioritization
* Marketing outreach planning
* Customer engagement strategies

The model should be used as a decision-support tool and not as the sole basis for business decisions.

---

## Data Used

The model was developed using the provided 'rfm_modeling_snapshot.csv' dataset.

The dataset contains customer-level information derived from historical customer activity available on or before each customer's snapshot date.

Feature categories include:

* Customer demographics
* Purchase behavior
* Product return behavior
* Customer support interactions
* Website engagement metrics
* Marketing engagement metrics
* Loyalty program information

### Target Variable

* 'churn_next_60d'

To prevent data leakage, only information available before the target prediction window was used as model input.

---

## Model Approach

Two machine learning pipelines were evaluated:

### Baseline Model

* Logistic Regression Pipeline

  * OneHotEncoder
  * Logistic Regression

### Advanced Model

* Random Forest Pipeline

  * OneHotEncoder
  * Random Forest Classifier

Model performance was compared using:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

The Logistic Regression Pipeline achieved the strongest overall validation performance and was selected as the final model.

The selected model was implemented as a Scikit-Learn Pipeline that combines feature preprocessing and classification into a single reusable workflow.

Categorical variables are automatically encoded using OneHotEncoder, while numerical variables are passed directly to the classifier.

### Selected Classification Threshold

* 0.50

Customers with predicted churn probabilities greater than or equal to 0.50 are classified as churners.

---

## Performance

### Validation Performance

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 80.95% |
| Precision | 80.74% |
| Recall    | 74.15% |
| F1 Score  | 77.30% |
| ROC-AUC   | 88.36% |

### Test Performance

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 80.95% |
| Precision | 82.50% |
| Recall    | 78.57% |
| F1 Score  | 80.49% |
| ROC-AUC   | 88.56% |

The close alignment between validation and test performance indicates that the model generalizes well to previously unseen customer data.

---

## Key Drivers of Predictions

Feature importance analysis identified the following variables as the strongest drivers of churn predictions:

1. 'return_rate_180d'
2. 'negative_ticket_rate_90d'
3. 'acquisition_channel_Organic'
4. 'preferred_category_Fragrance'
5. 'avg_discount_pct_180d'

These results suggest that customer satisfaction, support experience, loyalty characteristics and purchasing behavior play an important role in determining churn risk.

---

## Limitations

The model has several limitations:

* Customer behavior may change over time.
* External factors influencing churn may not be captured in the dataset.
* Predictions are probabilistic and not guaranteed outcomes.
* Some customers exhibit behavioral patterns that are difficult to classify accurately.
* Model performance may decline as customer preferences and business conditions evolve.

Regular monitoring and periodic retraining may be required to maintain performance.

---

## Ethical Risks

Potential risks associated with model usage include:

* Over-reliance on automated predictions.
* Misclassification of individual customers.
* Unnecessary targeting of customers predicted to churn.
* Missed retention opportunities for customers incorrectly classified as low risk.

Model predictions should always be considered alongside business context, operational knowledge and human judgment.

---

## Monitoring Needs

The following areas should be monitored after deployment:

### Model Performance

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

### Data Quality

* Missing values
* Invalid records
* Unexpected feature distributions

### Prediction Monitoring

* Churn prediction rate
* Prediction probability distribution
* Changes in customer behavior patterns

### Business Outcomes

* Retention campaign effectiveness
* Customer retention rate
* Churn rate trends

The pipeline should be retrained if performance deteriorates, customer behavior changes significantly or new customer categories emerge that are not well represented in the original training data.

---

## When the Model Should Not Be Used

This model should not be used for:

* Credit approval decisions
* Pricing decisions
* Eligibility decisions
* Employment decisions
* Legal or regulatory actions
* Decisions requiring complete certainty

The model is intended solely for churn-risk assessment and customer retention planning.

---

## Responsible Use

The model should be used to prioritize retention efforts and support customer engagement strategies.

Predictions should not be treated as definitive outcomes. Customers identified as high risk should be reviewed alongside additional business information before action is taken.

Human oversight should remain part of any decision-making process involving model predictions.

---

## Conclusion

The final Logistic Regression Pipeline achieved strong predictive performance while maintaining interpretability, reproducibility and deployment readiness.

The integrated preprocessing workflow ensures consistent feature transformations across training and production environments, making the model suitable for future deployment as a customer churn scoring service.
