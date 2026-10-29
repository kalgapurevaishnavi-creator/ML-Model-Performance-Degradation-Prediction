
import pandas as pd

from backend.app.ml.degradation.generate_labels import (
    generate_degradation_labels,
)


def test_generate_degradation_labels_detects_f1_drop():
    metrics = pd.DataFrame({
        "window": [
            "2024-01-31",
            "2024-02-29",
            "2024-03-31",
            "2024-04-30",
        ],
        "f1": [0.90, 0.88, 0.80, 0.79],
    })

    result = generate_degradation_labels(
        metrics,
        threshold=0.05,
        future_windows=2,
    )

    assert result.loc[0, "degradation_label"] == 1
    assert result.loc[1, "degradation_label"] == 1
    assert result.loc[2, "degradation_label"] == 0
    assert pd.isna(result.loc[3, "degradation_label"])
