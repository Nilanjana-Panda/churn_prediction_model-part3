from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)


def evaluate_model(
    y_true,
    predictions,
    probabilities
):
    """
    Calculate model metrics.
    """

    return {

        "accuracy": accuracy_score(
            y_true,
            predictions
        ),

        "precision": precision_score(
            y_true,
            predictions
        ),

        "recall": recall_score(
            y_true,
            predictions
        ),

        "f1_score": f1_score(
            y_true,
            predictions
        ),

        "roc_auc": roc_auc_score(
            y_true,
            probabilities
        )
    }