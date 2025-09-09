import { useEffect, useState } from "react";

export default function AlertsPage() {
  const [alerts, setAlerts] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/alerts")
      .then((res) => res.json())
      .then((data) => setAlerts(data));
  }, []);

  return (
    <div className="p-6">
      <h1 className="text-xl font-bold mb-4">Women Safety Alerts</h1>

      <div className="space-y-3">
        {alerts.map((a, i) => (
          <div key={i} className="p-4 border rounded shadow">
            <p className="font-bold">{a.message}</p>
            <p>{a.location}</p>
            <p className="text-sm text-gray-500">{a.time}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
