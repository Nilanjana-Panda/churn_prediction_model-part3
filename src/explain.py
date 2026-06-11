import pandas as pd


def get_feature_importance(
    pipeline
):
    """
    Generate feature importance table
    from a Logistic Regression Pipeline.
    """

    model = pipeline.named_steps[
        "classifier"
    ]

    feature_names = (
        pipeline
        .named_steps["preprocessor"]
        .get_feature_names_out()
    )

    importance = pd.DataFrame({

        "Feature": feature_names,

        "Coefficient": model.coef_[0]

    })

    importance[
        "Absolute_Coefficient"
    ] = (
        importance[
            "Coefficient"
        ].abs()
    )

    return (
        importance
        .sort_values(
            by="Absolute_Coefficient",
            ascending=False
        )
    )