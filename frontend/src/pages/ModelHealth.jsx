
import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api/v1";

export default function ModelHealth() {
  const [health, setHealth] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadHealth() {
      try {
        const response = await fetch(`${API}/health/`);

        if (!response.ok) {
          throw new Error("Unable to load model health.");
        }

        const result = await response.json();
        setHealth(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadHealth();
  }, []);

  if (loading) return (
    <div className="dashboard-page">
      <h2>Checking model health...</h2>
    </div>
  );

  if (error) {
    return (
      <div className="dashboard-page">
        <h1>Model Health</h1>
        <p className="error-message">{error}</p>
      </div>
    );
  }

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <div>
          <h1>Model Health</h1>
          <p>Availability of required model artifacts.</p>
        </div>
      </div>

      <section className="dashboard-section">
        <h2>
          Overall Status:{" "}
          <span
            style={{ color: health.status === "healthy" ? "#16a34a" : "#d97706" }}
          >
            {health.status?.toUpperCase()}
          </span>
        </h2>

        <p className="dashboard-note">
          Available Artifacts: {health.available_artifacts} /{" "}
          {health.total_artifacts}
        </p>

        <h3>Artifact Details</h3>

        <div className="health-grid">
          {Object.entries(health.artifacts || {}).map(([name, available]) => (
            <div className="health-item" key={name}>
              <p>{name.replaceAll("_", " ")}</p>
              <strong style={{ color: available ? "#16a34a" : "#dc2626" }}>
                {available ? "Available" : "Missing"}
              </strong>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
