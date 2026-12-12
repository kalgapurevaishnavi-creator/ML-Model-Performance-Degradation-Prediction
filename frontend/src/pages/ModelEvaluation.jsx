
import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api/v1";

function MetricCards({ title, data, experimental = false }) {
  if (!data || typeof data !== "object") {
    return (
      <div className="dashboard-section">
        <h2>{title}</h2>
        <p>Metrics not available.</p>
      </div>
    );
  }

  const metricNames = [
    ["Accuracy", data.accuracy],
    ["Precision", data.precision],
    ["Recall", data.recall],
    ["F1 Score", data.f1],
    ...(data.roc_auc !== undefined ? [["ROC-AUC", data.roc_auc]] : []),
  ];

  return (
    <div className="dashboard-section">
      <h2>{title}</h2>

      <div className="metric-grid">
        {metricNames.map(([name, value]) => (
          <div className="metric-card" key={name}>
            <h3>{name}</h3>
            <h2>
              {typeof value === "number"
                ? `${(value * 100).toFixed(2)}%`
                : "Not available"}
            </h2>
          </div>
        ))}
      </div>

      {experimental && (
        <div className="dashboard-note">
          <p>Training Rows: {data.train_rows ?? "N/A"}</p>
          <p>Testing Rows: {data.test_rows ?? "N/A"}</p>
          <p>{data.warning}</p>
        </div>
      )}
    </div>
  );
}

export default function ModelEvaluation() {
  const [metrics, setMetrics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadMetrics() {
      try {
        const response = await fetch(`${API}/models/`);

        if (!response.ok) {
          throw new Error("Unable to load model evaluation metrics.");
        }

        const result = await response.json();
        setMetrics(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadMetrics();
  }, []);

  if (loading) return <p>Loading model evaluation...</p>;

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <div>
          <h1>Model Evaluation</h1>
          <p>Evaluation metrics from the trained model artifacts.</p>
        </div>
      </div>

      {error && <p className="error-message">{error}</p>}

      {metrics && (
        <>
          <MetricCards
            title="Baseline Model Metrics"
            data={metrics.baseline_metrics}
          />

          <MetricCards
            title="Degradation Model Metrics"
            data={metrics.degradation_metrics}
            experimental
          />

          <div className="dashboard-section">
            <h2>Model Comparison</h2>

            <div className="table-container">
              <table className="performance-table">
                <thead>
                  <tr>
                    <th>Metric</th>
                    <th>Baseline Model</th>
                    <th>Degradation Model</th>
                  </tr>
                </thead>
                <tbody>
                  {[
                    ["Accuracy", "accuracy"],
                    ["Precision", "precision"],
                    ["Recall", "recall"],
                    ["F1 Score", "f1"],
                  ].map(([label, key]) => (
                    <tr key={key}>
                      <td>{label}</td>
                      <td>
                        {(metrics.baseline_metrics[key] * 100).toFixed(2)}%
                      </td>
                      <td>
                        {(metrics.degradation_metrics[key] * 100).toFixed(2)}%
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <p className="dashboard-note">
            Degradation model results are experimental because the available
            degradation dataset contains very few labeled windows.
          </p>
        </>
      )}
    </div>
  );
}
