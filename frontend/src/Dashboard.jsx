import { useEffect, useState } from "react";
import api from "./api";

function Dashboard({ onLogout }) {
  const [samples, setSamples] = useState([]);
  const [analytics, setAnalytics] = useState(null);
  const [me, setMe] = useState(null);

  useEffect(() => {
    const fetchAll = async () => {
      try {
        const [telemetryRes, analyticsRes, meRes] = await Promise.all([
          api.get("/telemetry/"),
          api.get("/analytics/"),
          api.get("/me"),
        ]);

        setSamples(telemetryRes.data);
        setAnalytics(analyticsRes.data);
        setMe(meRes.data);
      } catch (e) {
        console.error(e);
      }
    };

    fetchAll();
    const interval = setInterval(fetchAll, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif", background: "#f5f7fb", minHeight: "100vh" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "20px" }}>
        <div>
          <h1>Personal Health Monitoring Dashboard</h1>
          {me && <p>Signed in as: <b>{me.full_name}</b> ({me.email})</p>}
        </div>
        <button onClick={onLogout}>Logout</button>
      </div>

      {analytics && (
        <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: "16px", marginBottom: "24px" }}>
          <div style={cardStyle}>
            <h3>Sleep Score</h3>
            <p style={valueStyle}>{analytics.sleep_score}</p>
          </div>
          <div style={cardStyle}>
            <h3>Stress Level</h3>
            <p style={valueStyle}>{analytics.stress_level}</p>
          </div>
          <div style={cardStyle}>
            <h3>Insights</h3>
            {analytics.insights.length ? (
              <ul>
                {analytics.insights.map((item, idx) => <li key={idx}>{item}</li>)}
              </ul>
            ) : (
              <p>No insights</p>
            )}
          </div>
        </div>
      )}

      <div style={cardStyle}>
        <h2>Latest Telemetry</h2>
        <table border="1" cellPadding="8" style={{ width: "100%", borderCollapse: "collapse", background: "white" }}>
          <thead>
            <tr>
              <th>User</th>
              <th>Device</th>
              <th>Heart Rate</th>
              <th>SpO2</th>
              <th>Steps</th>
              <th>HRV</th>
              <th>Activity</th>
              <th>Sleep Stage</th>
              <th>Battery</th>
              <th>Timestamp</th>
            </tr>
          </thead>
          <tbody>
            {samples.map((s) => (
              <tr key={s.id}>
                <td>{s.user_id}</td>
                <td>{s.device_id}</td>
                <td>{s.heart_rate}</td>
                <td>{s.spo2}</td>
                <td>{s.steps_delta}</td>
                <td>{s.hrv}</td>
                <td>{s.activity}</td>
                <td>{s.sleep_stage ?? "-"}</td>
                <td>{s.battery}</td>
                <td>{new Date(s.timestamp).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

const cardStyle = {
  background: "white",
  padding: "20px",
  borderRadius: "12px",
  boxShadow: "0 2px 8px rgba(0,0,0,0.08)",
};

const valueStyle = {
  fontSize: "28px",
  fontWeight: "bold",
  margin: 0,
};

export default Dashboard;