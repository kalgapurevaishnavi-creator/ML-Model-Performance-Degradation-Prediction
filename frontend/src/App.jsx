
import { BrowserRouter, Routes, Route, NavLink, Navigate } from "react-router-dom";
import "./index.css";

import Dashboard from "./pages/Dashboard";
import DataDrift from "./pages/DataDrift";
import DegradationRisk from "./pages/DegradationRisk";
import History from "./pages/History";
import ModelEvaluation from "./pages/ModelEvaluation";
import ModelHealth from "./pages/ModelHealth";
import PerformanceMonitoring from "./pages/PerformanceMonitoring";

function Layout() {
  return (
    <main className="app">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-mark" aria-hidden="true">ML</span>
          <span>ML Monitor</span>
        </div>

        <nav className="sidebar-nav" aria-label="Primary navigation">
          <NavLink to="/dashboard"><span className="nav-icon" aria-hidden="true">▦</span><span>Dashboard</span></NavLink>
          <NavLink to="/performance"><span className="nav-icon" aria-hidden="true">↗</span><span>Performance</span></NavLink>
          <NavLink to="/drift"><span className="nav-icon" aria-hidden="true">⌁</span><span>Drift Analysis</span></NavLink>
          <NavLink to="/alerts"><span className="nav-icon" aria-hidden="true">⚠</span><span>Degradation Alerts</span></NavLink>
          <NavLink to="/history"><span className="nav-icon" aria-hidden="true">◷</span><span>History</span></NavLink>
          <NavLink to="/evaluation"><span className="nav-icon" aria-hidden="true">▤</span><span>Model Evaluation</span></NavLink>
          <NavLink to="/health"><span className="nav-icon" aria-hidden="true">♥</span><span>Model Health</span></NavLink>
        </nav>
      </aside>

      <section className="main-content">
        <header className="topbar">
          <div>
            <p className="topbar-eyebrow">ML Operations</p>
            <p className="topbar-title">Model Monitoring Workspace</p>
          </div>
          <div className="workspace-badge" aria-label="Backend workspace">
            <span className="workspace-dot" aria-hidden="true"></span>
            Monitoring Workspace
          </div>
        </header>
        <div className="page-content">
          <Routes>
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/performance" element={<PerformanceMonitoring />} />
            <Route path="/drift" element={<DataDrift />} />
            <Route path="/alerts" element={<DegradationRisk />} />
            <Route path="/history" element={<History />} />
            <Route path="/evaluation" element={<ModelEvaluation />} />
            <Route path="/health" element={<ModelHealth />} />
          </Routes>
        </div>
      </section>
    </main>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <Layout />
    </BrowserRouter>
  );
}
