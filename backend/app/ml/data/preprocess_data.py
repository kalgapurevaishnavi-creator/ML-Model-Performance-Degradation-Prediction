from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


PROJECT_ROOT = Path(__file__).resolve().parents[4]

DATA_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "data"
    / "raw"
    / "hotel_bookings.csv"
)

TARGET_COLUMN = "is_canceled"

EXCLUDED_COLUMNS = [
    "reservation_status",
    "reservation_status_date",
]


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the original hotel bookings dataset."""
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    return pd.read_csv(path)


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """Build preprocessing pipelines for numeric and categorical features."""
    numeric_features = X.select_dtypes(include=["number"]).columns.tolist()
    categorical_features = X.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="constant", fill_value="Unknown"),
            ),
            (
                "encoder",
                OneHotEncoder(handle_unknown="ignore"),
            ),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric_features),
            ("categorical", categorical_pipeline, categorical_features),
        ],
        remainder="drop",
    )


def prepare_features(df: pd.DataFrame):
    """Separate target and remove columns that could cause target leakage."""
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Missing target column: {TARGET_COLUMN}")

    X = df.drop(
        columns=[TARGET_COLUMN, *EXCLUDED_COLUMNS],
        errors="ignore",
    )
    y = df[TARGET_COLUMN].astype(int)

    return X, y