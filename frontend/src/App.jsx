import { useEffect, useState } from "react";

export default function App() {
  const [apiStatus, setApiStatus] = useState("Checking...");
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/health")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Backend request failed");
        }
        return response.json();
      })
      .then((data) => {
        setApiStatus(data.status || "Connected");
        setError("");
      })
      .catch(() => {
        setApiStatus("Disconnected");
        setError("Backend API शी connection झाले नाही.");
      });
  }, []);

  return (
    <main className="app">
      <header className="topbar">
        <div>
          <p className="eyebrow">MACHINE LEARNING MONITORING</p>
          <h1>Model Performance Dashboard</h1>
          <p className="subtitle">
            Monitor model health and detect potential performance degradation.
          </p>
        </div>

        <span className="status">
          API: {apiStatus}
        </span>
      </header>

      <section className="metrics-grid">
        <article className="metric-card">
          <p>Model Status</p>
          <h2>Experimental</h2>
          <span>Prototype only</span>
        </article>

        <article className="metric-card">
          <p>Evaluation Windows</p>
          <h2>5</h2>
          <span>Very limited historical data</span>
        </article>

        <article className="metric-card">
          <p>Monitoring</p>
          <h2>{apiStatus === "healthy" ? "Connected" : apiStatus}</h2>
          <span>Backend health check</span>
        </article>
      </section>

      {error && <p role="alert">{error}</p>}

      <section className="notice">
        <h2>Important limitation</h2>
        <p>
          The current degradation model uses only five labelled time windows.
          Predictions are experimental and are not reliable for production use.
        </p>
      </section>
    </main>
  );
}

