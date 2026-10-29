
import pandas as pd

from backend.app.ml.degradation.train import FEATURE_COLUMNS


def test_training_feature_columns_exist_in_dataset():
    df = pd.read_csv(
        "backend/app/ml/artifacts/degradation_dataset.csv"
    )

    for column in FEATURE_COLUMNS:
        assert column in df.columns, f"Missing feature column: {column}"

    assert "degradation_label" in df.columns
    assert not df.empty
