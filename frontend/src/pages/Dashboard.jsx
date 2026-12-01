import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../lib/api";
import StatCard from "../components/StatCard";
import AIDot from "../components/AIDot";

export default function Dashboard() {
  const [s, setS] = useState(null);
  const [approvals, setApprovals] = useState([]);

  useEffect(() => {
    (async () => {
      const [ov, ap] = await Promise.all([api.get("/analytics/overview"), api.get("/approvals")]);
      setS(ov.data); setApprovals(ap.data.slice(0, 5));
    })();
  }, []);

  return (
    <div className="p-8 max-w-6xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-stone-ink">Dashboard</h1>
        <p className="text-sm text-stone-muted mt-1">Your AI is working while you read this.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <StatCard label="Active leads" value={s?.leads_new ?? "—"} accent="teal" />
        <StatCard label="Properties" value={s?.properties ?? "—"} accent="forest" />
        <StatCard label="Pending approvals" value={s?.pending_approvals ?? "—"} accent="amber" />
        <StatCard label="Appointments" value={s?.appointments ?? "—"} accent="teal" />
      </div>

      <div className="card p-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="font-semibold text-stone-ink">Approval Center</h2>
          <AIDot label="AI awaiting you" />
        </div>
        {approvals.length === 0 ? (
          <div className="text-sm text-stone-muted py-8 text-center">
            Nothing waiting. Your AI is handling things autonomously.
          </div>
        ) : (
          <ul className="divide-y divide-stone-border -mx-2">
            {approvals.map((a) => (
              <li key={a.id} className="px-2 py-3 flex items-center justify-between gap-4">
                <div className="min-w-0">
                  <div className="font-medium text-stone-ink truncate">{a.title}</div>
                  <div className="text-xs text-stone-muted">{a.type.replace(/_/g, " ")}</div>
                </div>
                <Link to={`/approvals/${a.id}`} className="btn-primary text-sm whitespace-nowrap">
                  Review
                </Link>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
