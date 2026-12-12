
import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  Legend,
} from "recharts";

const API = "http://127.0.0.1:8000/api/v1";

export default function PerformanceMonitoring() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadPerformance() {
      try {
        setLoading(true);
        setError("");

        const response = await fetch(`${API}/monitoring/`);

        if (!response.ok) {
          throw new Error("Unable to load performance data.");
        }

        const result = await response.json();
        setData(result.performance || []);
      } catch (err) {
        setError(err.message || "Something went wrong.");
      } finally {
        setLoading(false);
      }
    }

    loadPerformance();
  }, []);

  const formatMetric = (value) =>
    typeof value === "number"
      ? `${(value * 100).toFixed(2)}%`
      : "N/A";

  if (loading) {
    return (
      <div className="dashboard-page">
        <h2>Loading performance data...</h2>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-page">
        <h1>Performance Monitoring</h1>
        <p className="error-message">{error}</p>
        <p>Check that the FastAPI backend is running.</p>
      </div>
    );
  }

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <h1>Performance Monitoring</h1>
        <p>
          Historical model performance from backend data
          (January–August 2017).
        </p>
      </div>

      <div className="metric-grid">
        <div className="metric-card">
          <p>Total Performance Windows</p>
          <h2>{data.length}</h2>
        </div>

        <div className="metric-card">
          <p>Latest Accuracy</p>
          <h2>
            {formatMetric(data[data.length - 1]?.accuracy)}
          </h2>
        </div>

        <div className="metric-card">
          <p>Latest F1 Score</p>
          <h2>
            {formatMetric(data[data.length - 1]?.f1)}
          </h2>
        </div>

        <div className="metric-card">
          <p>Latest ROC AUC</p>
          <h2>
            {formatMetric(data[data.length - 1]?.roc_auc)}
          </h2>
        </div>
      </div>

      <section className="dashboard-section">
        <h2>Performance Trends</h2>

        {data.length > 0 ? (
          <ResponsiveContainer width="100%" height={350}>
            <LineChart
              data={data}
              margin={{
                top: 10,
                right: 20,
                left: 10,
                bottom: 15,
              }}
            >
              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#e2e8f0"
              />

              <XAxis
                dataKey="window"
                tick={{ fontSize: 11 }}
                angle={-20}
                textAnchor="end"
                height={55}
              />

              <YAxis
                domain={[0, 1]}
                tickFormatter={(value) =>
                  `${(value * 100).toFixed(0)}%`
                }
              />

              <Tooltip
                formatter={(value) => formatMetric(value)}
                labelFormatter={(label) => `Window: ${label}`}
              />

              <Legend />

              <Line
                type="monotone"
                dataKey="accuracy"
                stroke="#2563eb"
                strokeWidth={3}
                name="Accuracy"
                dot={{ r: 4 }}
              />

              <Line
                type="monotone"
                dataKey="precision"
                stroke="#16a34a"
                strokeWidth={2}
                name="Precision"
                dot={{ r: 3 }}
              />

              <Line
                type="monotone"
                dataKey="recall"
                stroke="#f59e0b"
                strokeWidth={2}
                name="Recall"
                dot={{ r: 3 }}
              />

              <Line
                type="monotone"
                dataKey="f1"
                stroke="#dc2626"
                strokeWidth={2}
                name="F1 Score"
                dot={{ r: 3 }}
              />
            </LineChart>
          </ResponsiveContainer>
        ) : (
          <p>No performance records available.</p>
        )}
      </section>

      <section className="dashboard-section">
        <h2>Performance Records</h2>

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
                  <th>ROC AUC</th>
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
          <p>No performance records available.</p>
        )}
      </section>

      <p className="dashboard-note">
        Data is loaded from existing backend performance artifacts.
        These are historical records, not live production metrics.
      </p>
    </div>
  );
}
