# Error Analysis

## Overview

The final Logistic Regression Pipeline was evaluated on an unseen test dataset to better understand the types of prediction errors produced by the model.

### Test Performance

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 80.95% |
| Precision | 82.50% |
| Recall    | 78.57% |
| F1 Score  | 80.49% |
| ROC-AUC   | 88.56% |

### Confusion Matrix

| Actual / Predicted | Non-Churn | Churn |
| ------------------ | --------- | ----- |
| Non-Churn          | 140       | 28    |
| Churn              | 36        | 132   |

The model produced 28 false positives and 36 false negatives on the test dataset.

---

## False Positive Analysis

False positives are customers predicted to churn who ultimately remained active.

### Business Impact

* Retention campaigns may be triggered unnecessarily.
* Marketing and incentive costs may increase.
* Customer success resources may be allocated to customers who were not at immediate risk.

Although these errors increase operational costs, the customer remains active. As a result, false positives generally represent a lower business risk than false negatives.

### Common Characteristics

Many false positive customers exhibited behaviors commonly associated with churn, including:

* Higher product return rates.
* Lower purchase frequency.
* Reduced engagement activity.
* Customer profiles similar to actual churners.

These observations suggest that the model identified legitimate churn-related signals, even though some customers ultimately remained active.

---

## False Negative Analysis

False negatives are customers who actually churned but were predicted as non-churners.

### Business Impact

* No retention action is taken.
* Potential revenue is lost.
* Customer lifetime value decreases.
* Opportunities for intervention are missed.

False negatives represent the more costly error because customers leave without receiving any retention support.

### Common Characteristics

Many false negative customers displayed:

* Moderate engagement before churn.
* Recent purchases despite future churn.
* Customer behavior that appeared similar to retained customers.
* Limited warning signals within the available feature set.

These cases highlight the difficulty of identifying customers whose churn behavior is less obvious.

Because false negatives result in missed retention opportunities, reducing these errors should remain a priority for future model improvements.

---

## Customer Example Review

A sample of misclassified customers was reviewed using the exported file:

`outputs/tables/error_analysis_cases.csv`

The review included both false positive and false negative examples.

Several customers displayed mixed behavioral patterns that made classification difficult. Some customers exhibited strong churn indicators but remained active, while others appeared engaged shortly before eventually churning.

These examples demonstrate that customer behavior is inherently complex and cannot always be fully explained using historical activity alone.

---

## Key Findings

1. Product return behavior was a strong indicator of churn risk.
2. Negative customer support experiences were associated with increased churn likelihood.
3. Loyalty-related features were generally associated with lower churn probability.
4. Organically acquired customers tended to demonstrate stronger retention.
5. False negatives represented the largest business risk because they resulted in missed retention opportunities.

---

## Recommendations

* Monitor customers with high product return rates.
* Prioritize customers with negative support experiences.
* Strengthen customer loyalty and engagement initiatives.
* Continuously monitor model performance after deployment.
* Retrain the model periodically using updated customer data.
* Investigate additional behavioral features that may help reduce false negatives.

---

## Conclusion

The final Logistic Regression Pipeline achieved strong predictive performance while maintaining balanced error rates across both customer classes.

Most prediction errors occurred among customers exhibiting mixed behavioral signals that were difficult to distinguish using historical data alone. Despite these challenges, the model successfully identified the majority of customers at risk of churn and provides valuable support for customer retention efforts.

Ongoing monitoring and periodic retraining will help maintain performance as customer behavior evolves over time.

