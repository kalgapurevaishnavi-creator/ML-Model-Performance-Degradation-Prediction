
import pandas as pd


def aggregate_windows(
    df: pd.DataFrame,
    window: str = "M",
) -> pd.DataFrame:
    """Aggregate booking data into chronological time windows."""

    required_columns = [
        "arrival_date_year",
        "arrival_date_month",
        "arrival_date_day_of_month",
        "is_canceled",
        "lead_time",
    ]

    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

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

    data = df.copy()
    data["month_number"] = data["arrival_date_month"].map(month_numbers)

    if data["month_number"].isna().any():
        raise ValueError("Unknown month name found in arrival_date_month")

    data["arrival_date"] = pd.to_datetime(
        {
            "year": data["arrival_date_year"],
            "month": data["month_number"],
            "day": data["arrival_date_day_of_month"],
        },
        errors="coerce",
    )

    data = data.dropna(subset=["arrival_date"])
    data = data.sort_values("arrival_date")

    data = data.set_index("arrival_date")

    result = data.resample(window).agg(
        bookings=("is_canceled", "size"),
        cancellations=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", "mean"),
        average_lead_time=("lead_time", "mean"),
    )

    result = result[result["bookings"] > 0].reset_index()
    result["window_id"] = range(len(result))

    return result
