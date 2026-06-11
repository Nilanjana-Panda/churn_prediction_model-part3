import joblib

from src.data_loader import load_data


def main():

    # Load dataset
    data = load_data(
        "data/raw/rfm_modeling_snapshot.csv"
    )

    print(
        f"Dataset Shape: {data.shape}"
    )

    # Load trained model
    model = joblib.load(
        "models/model.pkl"
    )

    print(
        "Model loaded successfully."
    )

    print(
        f"Model Type: {type(model).__name__}"
    )


if __name__ == "__main__":
    main()