
import pandas as pd

from backend.app.ml.data.preprocess_data import (
    load_data,
    prepare_features,
)
from backend.app.ml.monitoring.window_performance import (
    evaluate_windows,
)
import joblib


MODEL_PATH = "backend/app/ml/artifacts/baseline_model.joblib"


def main():
    df = load_data()

    month_numbers = {
        "January": 1,
        "February": 2,
        "March": 3,
        "April": 4,
        "May": 5,
        "June": 6,
        "July": 7,
        "August": 8,
        "September": 9,
        "October": 10,
        "November": 11,
        "December": 12,
    }

    df["month_number"] = df["arrival_date_month"].map(month_numbers)

    df["arrival_date"] = pd.to_datetime(
        {
            "year": df["arrival_date_year"],
            "month": df["month_number"],
            "day": df["arrival_date_day_of_month"],
        },
        errors="coerce",
    )

    df = df.dropna(subset=["arrival_date"])

    model = joblib.load(MODEL_PATH)

    results = evaluate_windows(df, model)

    output_path = "backend/app/ml/artifacts/window_performance.csv"
    results.to_csv(output_path, index=False)

    print(results.to_string(index=False))
    print(f"\nSaved results to: {output_path}")


if __name__ == "__main__":
    main()
