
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

const API = "/api/v1";

export default function Dashboard() {
  const [performance, setPerformance] = useState([]);
  const [health, setHealth] = useState(null);
  const [models, setModels] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDashboard() {
      try {
        setLoading(true);
        setError("");

        const [performanceRes, healthRes, modelsRes] =
          await Promise.all([
            fetch(`${API}/monitoring/`),
            fetch(`${API}/health/`),
            fetch(`${API}/models/`),
          ]);

        if (
          !performanceRes.ok ||
          !healthRes.ok ||
          !modelsRes.ok
        ) {
          throw new Error("Unable to load dashboard data.");
        }

        const [performanceData, healthData, modelsData] =
          await Promise.all([
            performanceRes.json(),
            healthRes.json(),
            modelsRes.json(),
          ]);

        setPerformance(performanceData.performance || []);
        setHealth(healthData);
        setModels(modelsData);
      } catch (err) {
        setError(err.message || "Something went wrong.");
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  const latest = performance[performance.length - 1];

  const metricCards = [
    {
      title: "Latest Accuracy",
      value: latest?.accuracy,
      color: "#2563eb",
    },
    {
      title: "Latest F1 Score",
      value: latest?.f1,
      color: "#16a34a",
    },
    {
      title: "Latest Precision",
      value: latest?.precision,
      color: "#9333ea",
    },
    {
      title: "Latest Recall",
      value: latest?.recall,
      color: "#ea580c",
    },
  ];

  if (loading) {
    return (
      <div className="dashboard-page">
        <h2>Loading dashboard data...</h2>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-page">
        <h1>ML Model Monitoring Dashboard</h1>
        <p className="error-message">{error}</p>
        <p>Check that the FastAPI backend is running.</p>
      </div>
    );
  }

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <h1>ML Model Monitoring Dashboard</h1>
        <p>
          Historical model performance monitoring
          (January–August 2017).
        </p>
      </div>

      <div className="metric-grid">
        {metricCards.map((card) => (
          <div className="metric-card" key={card.title}>
            <p>{card.title}</p>
            <h2 style={{ color: card.color }}>
              {typeof card.value === "number"
                ? `${(card.value * 100).toFixed(2)}%`
                : "N/A"}
            </h2>
          </div>
        ))}
      </div>

      <section className="dashboard-section">
        <h2>Model Performance History</h2>

        {performance.length > 0 ? (
          <ResponsiveContainer width="100%" height={350}>
            <LineChart
              data={performance}
              margin={{
                top: 10,
                right: 20,
                left: 0,
                bottom: 10,
              }}
            >
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis
                dataKey="window"
                tick={{ fontSize: 12 }}
              />
              <YAxis
                domain={[0, 1]}
                tickFormatter={(value) =>
                  `${(value * 100).toFixed(0)}%`
                }
              />
              <Tooltip
                formatter={(value) =>
                  `${(value * 100).toFixed(2)}%`
                }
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
                dataKey="f1"
                stroke="#16a34a"
                strokeWidth={3}
                name="F1 Score"
                dot={{ r: 4 }}
              />
            </LineChart>
          </ResponsiveContainer>
        ) : (
          <p>No performance history available.</p>
        )}
      </section>

      <section className="dashboard-section">
        <h2>System Health</h2>

        <div className="health-grid">
          <div className="health-item">
            <p>Status</p>
            <strong>{health?.status || "Unknown"}</strong>
          </div>

          <div className="health-item">
            <p>Available Artifacts</p>
            <strong>
              {health?.available_artifacts ?? "N/A"} /{" "}
              {health?.total_artifacts ?? "N/A"}
            </strong>
          </div>

          <div className="health-item">
            <p>Performance Windows</p>
            <strong>{performance.length}</strong>
          </div>
        </div>

        <h3>Model Metrics Availability</h3>

        <div className="health-grid">
          <div className="health-item">
            <p>Baseline Metrics</p>
            <strong>
              {models?.baseline_metrics
                ? "Available"
                : "Not Available"}
            </strong>
          </div>

          <div className="health-item">
            <p>Degradation Metrics</p>
            <strong>
              {models?.degradation_metrics
                ? "Available"
                : "Not Available"}
            </strong>
          </div>
        </div>
      </section>

      <p className="dashboard-note">
        Data is loaded from the project's existing backend
        artifacts. This dashboard displays historical data,
        not live production monitoring.
      </p>
    </div>
  );
}
