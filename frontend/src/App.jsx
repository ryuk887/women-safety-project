import { Link } from "react-router-dom";

export default function App() {
  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Women Safety Project</h1>

      <nav className="space-x-4">
        <Link to="/alerts" className="text-blue-600 hover:underline">
          View Alerts
        </Link>
        <Link to="/submit" className="text-blue-600 hover:underline">
          Submit Alert
        </Link>
      </nav>
    </div>
  );
}
