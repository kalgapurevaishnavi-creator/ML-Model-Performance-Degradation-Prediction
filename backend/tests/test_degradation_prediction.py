
import pandas as pd

from backend.app.ml.degradation.predict import FEATURE_COLUMNS


def test_prediction_features_are_available():
    df = pd.read_csv(
        "backend/app/ml/artifacts/degradation_dataset.csv"
    )

    assert not df.empty, "Dataset should not be empty"

    for column in FEATURE_COLUMNS:
        assert column in df.columns, f"Missing prediction feature: {column}"

    latest = df.iloc[[-1]]
    assert latest[FEATURE_COLUMNS].shape == (1, len(FEATURE_COLUMNS))
