
import pandas as pd

from backend.app.ml.monitoring.performance_monitor import (
    calculate_performance,
)


def evaluate_windows(
    df: pd.DataFrame,
    model,
    window_column: str = "arrival_date",
    target_column: str = "is_canceled",
) -> pd.DataFrame:
    """Evaluate model performance monthly on unseen 2017 data."""

    if window_column not in df.columns:
        raise ValueError(f"Missing column: {window_column}")

    if target_column not in df.columns:
        raise ValueError(f"Missing column: {target_column}")

    data = df.copy()
    data[window_column] = pd.to_datetime(
        data[window_column],
        errors="coerce",
    )
    data = data.dropna(subset=[window_column])
    data = data.sort_values(window_column)

    # Only evaluate on the unseen 2017 test period.
    data = data[data[window_column].dt.year == 2017].copy()

    if data.empty:
        raise ValueError("No 2017 test data found.")

    excluded_columns = {
        target_column,
        "reservation_status",
        "reservation_status_date",
        window_column,
        "month_number",
    }

    results = []

    for window_date, group in data.groupby(
        pd.Grouper(key=window_column, freq="ME")
    ):
        if group.empty:
            continue

        y_true = group[target_column].astype(int)

        # Keep arrival_date_year, arrival_date_month,
        # and arrival_date_day_of_month because the
        # trained model expects these features.
        X = group.drop(
            columns=[
                col
                for col in excluded_columns
                if col in group.columns
            ],
            errors="ignore",
        )

        predictions = model.predict(X)
        probabilities = model.predict_proba(X)[:, 1]

        metrics = calculate_performance(
            y_true,
            predictions,
            probabilities,
        )

        results.append(
            {
                "window": window_date,
                "rows": len(group),
                **metrics,
            }
        )

    return pd.DataFrame(results)
