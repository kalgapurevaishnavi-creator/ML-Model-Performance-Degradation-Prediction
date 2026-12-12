import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api/v1";

export default function DegradationRisk() {
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadPrediction() {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API}/degradation/predict`);

      if (!response.ok) {
        throw new Error("Unable to load degradation prediction.");
      }

      const result = await response.json();
      setPrediction(result);
    } catch (err) {
      setError(err.message);
      setPrediction(null);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadPrediction();
  }, []);

  const isDegraded = prediction?.predicted_class === 1;

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <div>
          <h1>Degradation Risk</h1>
          <p>Model degradation prediction from the backend.</p>
        </div>

        <button
          onClick={loadPrediction}
          disabled={loading}
          className="refresh-button"
        >
          {loading ? "Loading..." : "Refresh Prediction"}
        </button>
      </div>

      {loading && <p>Loading prediction...</p>}

      {error && <p className="error-message">{error}</p>}

      {prediction && !loading && (
        <>
          <div className="dashboard-section">
            <h2>
              Risk Status:{" "}
              <span style={{ color: isDegraded ? "#dc2626" : "#16a34a" }}>
                {isDegraded ? "Potential Degradation" : "No Degradation"}
              </span>
            </h2>

            <div className="metric-grid">
              <div className="metric-card">
                <h3>Prediction</h3>
                <h2>{prediction.prediction}</h2>
              </div>

              <div className="metric-card">
                <h3>Estimated Probability</h3>
                <h2>
                  {typeof prediction.estimated_probability === "number"
                    ? `${(prediction.estimated_probability * 100).toFixed(2)}%`
                    : "Not available"}
                </h2>
              </div>

              <div className="metric-card">
                <h3>Prediction Window</h3>
                <h2>{prediction.window || "Not available"}</h2>
              </div>
            </div>
          </div>

          <div className="dashboard-section">
            <h2>Prediction Details</h2>
            <p>
              <strong>Predicted Class:</strong> {prediction.predicted_class}
            </p>

            <p className="dashboard-note">
              {prediction.warning}
            </p>
          </div>
        </>
      )}
    </div>
  );
}