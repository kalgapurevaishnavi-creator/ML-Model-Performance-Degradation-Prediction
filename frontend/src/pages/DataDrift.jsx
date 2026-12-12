
import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api/v1";

export default function DataDrift() {
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDriftReport() {
      try {
        setLoading(true);
        setError("");

        const response = await fetch(`${API}/drift/`);

        if (!response.ok) {
          throw new Error("Unable to load drift report.");
        }

        const result = await response.json();
        setReport(result.report || null);
      } catch (err) {
        setError(err.message || "Something went wrong.");
      } finally {
        setLoading(false);
      }
    }

    loadDriftReport();
  }, []);

  if (loading) {
    return (
      <div className="dashboard-page">
        <h2>Loading drift report...</h2>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-page">
        <h1>Data Drift Analysis</h1>
        <p className="error-message">{error}</p>
        <p>Check that the FastAPI backend is running.</p>
      </div>
    );
  }

  if (!report) {
    return (
      <div className="dashboard-page">
        <h1>Data Drift Analysis</h1>
        <p>No drift report data available.</p>
      </div>
    );
  }

  const results = report.results || [];
  const driftCount = report.features_with_drift ?? 0;
  const noDriftCount = report.features_without_drift ?? 0;

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <h1>Data Drift Analysis</h1>
        <p>
          Historical feature distribution comparison from backend drift report.
        </p>
      </div>

      <div className="metric-grid">
        <div className="metric-card">
          <p>Total Features Tested</p>
          <h2>{report.features_tested ?? results.length}</h2>
        </div>

        <div className="metric-card">
          <p>Features With Drift</p>
          <h2 style={{ color: "#dc2626" }}>{driftCount}</h2>
        </div>

        <div className="metric-card">
          <p>Features Without Drift</p>
          <h2 style={{ color: "#16a34a" }}>{noDriftCount}</h2>
        </div>

        <div className="metric-card">
          <p>Drift Percentage</p>
          <h2>
            {report.features_tested
              ? `${(
                  (driftCount / report.features_tested) *
                  100
                ).toFixed(2)}%`
              : "N/A"}
          </h2>
        </div>
      </div>

      <section className="dashboard-section">
        <h2>Reference vs Current Period</h2>

        <div className="health-grid">
          <div className="health-item">
            <p>Reference Period</p>
            <strong>{report.reference_period || "N/A"}</strong>
            <p>Rows: {report.reference_rows ?? "N/A"}</p>
          </div>

          <div className="health-item">
            <p>Current Period</p>
            <strong>{report.current_period || "N/A"}</strong>
            <p>Rows: {report.current_rows ?? "N/A"}</p>
          </div>
        </div>
      </section>

      <section className="dashboard-section">
        <h2>Feature Drift Results</h2>

        {results.length > 0 ? (
          <div className="table-container">
            <table className="performance-table">
              <thead>
                <tr>
                  <th>Feature</th>
                  <th>KS Statistic</th>
                  <th>P-Value</th>
                  <th>Drift Status</th>
                </tr>
              </thead>

              <tbody>
                {results.map((item) => (
                  <tr key={item.feature}>
                    <td>{item.feature}</td>
                    <td>
                      {typeof item.ks_statistic === "number"
                        ? item.ks_statistic.toFixed(4)
                        : "N/A"}
                    </td>
                    <td>
                      {typeof item.p_value === "number"
                        ? item.p_value.toFixed(6)
                        : "N/A"}
                    </td>
                    <td>
                      <span
                        className={
                          item.drift_detected
                            ? "drift-status drift-detected"
                            : "drift-status drift-clear"
                        }
                      >
                        {item.drift_detected
                          ? "Drift Detected"
                          : "No Drift"}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p>No feature-level results available.</p>
        )}
      </section>

      <p className="dashboard-note">
        Results are based on the project's historical reference and current
        datasets. Statistical drift does not automatically mean model
        performance has degraded.
      </p>
    </div>
  );
}
