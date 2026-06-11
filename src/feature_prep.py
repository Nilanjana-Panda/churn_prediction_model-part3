def prepare_features(df):
    """
    Prepare modeling features for training.

    Feature encoding is handled by the
    Scikit-Learn preprocessing pipeline
    (OneHotEncoder + ColumnTransformer),
    so this function currently returns
    the input dataframe unchanged.
    """

    return df