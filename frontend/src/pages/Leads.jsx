import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../lib/api";

export default function Leads() {
  const [leads, setLeads] = useState([]);
  useEffect(() => { api.get("/leads").then((r) => setLeads(r.data)); }, []);

  return (
    <div className="p-8 max-w-6xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-semibold">Leads</h1>
      </div>
      <div className="card overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-stone-bg text-stone-muted text-xs uppercase tracking-wide">
            <tr>
              <th className="text-left px-5 py-3 font-medium">Client</th>
              <th className="text-left px-5 py-3 font-medium">Intent</th>
              <th className="text-left px-5 py-3 font-medium">Status</th>
              <th className="text-left px-5 py-3 font-medium">Area</th>
              <th className="text-right px-5 py-3 font-medium">Budget</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-stone-border">
            {leads.map((l) => (
              <tr key={l.id} className="hover:bg-stone-bg/60">
                <td className="px-5 py-3">
                  <Link to={`/leads/${l.id}`} className="font-medium text-stone-ink hover:text-teal">
                    {l.client_name || l.client_phone || "Unknown"}
                  </Link>
                </td>
                <td className="px-5 py-3 capitalize text-stone-ink2">{l.intent}</td>
                <td className="px-5 py-3">
                  <span className="text-xs px-2 py-0.5 rounded-md bg-teal-light text-teal-dark capitalize">
                    {l.status.replace("_", " ")}
                  </span>
                </td>
                <td className="px-5 py-3 text-stone-ink2">{l.preferred_location || "—"}</td>
                <td className="px-5 py-3 text-right font-mono">
                  {l.budget_max ? l.budget_max.toLocaleString() : "—"}
                </td>
              </tr>
            ))}
            {leads.length === 0 && (
              <tr><td colSpan="5" className="px-5 py-12 text-center text-stone-muted">
                No leads yet. Try the AI Inbox to simulate one.
              </td></tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
