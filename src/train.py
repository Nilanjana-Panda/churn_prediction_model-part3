from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


def train_model(
    X_train,
    y_train,
    categorical_columns
):
    """
    Train Logistic Regression Pipeline.
    """

    preprocessor = ColumnTransformer(

        transformers=[

            (
                "categorical",

                OneHotEncoder(
                    drop="first",
                    handle_unknown="ignore"
                ),

                categorical_columns
            )

        ],

        remainder="passthrough"

    )

    model = Pipeline([

        (
            "preprocessor",
            preprocessor
        ),

        (
            "classifier",

            LogisticRegression(
                max_iter=1000,
                random_state=42
            )
        )

    ])

    model.fit(
        X_train,
        y_train
    )

    return model