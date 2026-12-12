
import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api/v1";

export default function History() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadHistory() {
      try {
        const response = await fetch(`${API}/monitoring/`);

        if (!response.ok) {
          throw new Error(`Unable to load history: ${response.status}`);
        }

        const result = await response.json();

        // API response contains records inside "performance"
        setData(result.performance || []);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadHistory();
  }, []);

  const formatMetric = (value) => {
    return typeof value === "number"
      ? `${(value * 100).toFixed(2)}%`
      : "N/A";
  };

  if (loading) {
    return (
      <div className="dashboard-page">
        <h2>Loading history...</h2>
      </div>
    );
  }

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <div>
          <h1>Performance History</h1>
          <p>
            Historical model performance records from January to August 2017.
          </p>
        </div>
      </div>

      {error && <p className="error-message">{error}</p>}

      {!error && (
        <>
          <div className="metric-grid">
            <div className="metric-card">
              <h3>Total Historical Records</h3>
              <h2>{data.length}</h2>
            </div>

            <div className="metric-card">
              <h3>First Recorded Window</h3>
              <h2>{data[0]?.window || "N/A"}</h2>
            </div>

            <div className="metric-card">
              <h3>Latest Recorded Window</h3>
              <h2>{data[data.length - 1]?.window || "N/A"}</h2>
            </div>
          </div>

          <section className="dashboard-section">
            <h2>Historical Performance Records</h2>

            {data.length > 0 ? (
              <div className="table-container">
                <table className="performance-table">
                  <thead>
                    <tr>
                      <th>Window</th>
                      <th>Rows</th>
                      <th>Accuracy</th>
                      <th>Precision</th>
                      <th>Recall</th>
                      <th>F1 Score</th>
                      <th>ROC-AUC</th>
                    </tr>
                  </thead>

                  <tbody>
                    {data.map((row, index) => (
                      <tr key={`${row.window}-${index}`}>
                        <td>{row.window}</td>
                        <td>{row.rows}</td>
                        <td>{formatMetric(row.accuracy)}</td>
                        <td>{formatMetric(row.precision)}</td>
                        <td>{formatMetric(row.recall)}</td>
                        <td>{formatMetric(row.f1)}</td>
                        <td>{formatMetric(row.roc_auc)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p>No historical records available.</p>
            )}
          </section>

          <p className="dashboard-note">
            These are historical records from the available dataset,
            not live production monitoring data.
          </p>
        </>
      )}
    </div>
  );
}
