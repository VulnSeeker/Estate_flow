import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../lib/api";

export default function Approvals() {
  const [items, setItems] = useState([]);
  useEffect(() => { api.get("/approvals").then((r) => setItems(r.data)); }, []);

  return (
    <div className="p-8 max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-semibold">Approval Center</h1>
      <div className="card divide-y divide-stone-border">
        {items.length === 0 && (
          <div className="p-12 text-center text-stone-muted text-sm">All clear.</div>
        )}
        {items.map((a) => (
          <div key={a.id} className="p-5 flex items-center justify-between gap-4">
            <div className="min-w-0">
              <div className="font-medium text-stone-ink">{a.title}</div>
              <div className="text-xs text-stone-muted mt-0.5">
                {a.type.replace(/_/g, " ")} · {new Date(a.created_at).toLocaleString()}
              </div>
            </div>
            <Link to={`/approvals/${a.id}`} className="btn-primary text-sm whitespace-nowrap">
              Review
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
}
