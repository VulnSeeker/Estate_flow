import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../lib/api";

export default function LeadDetail() {
  const { id } = useParams();
  const [lead, setLead] = useState(null);
  useEffect(() => { api.get(`/leads/${id}`).then((r) => setLead(r.data)); }, [id]);
  if (!lead) return <div className="p-8 text-stone-muted">Loading…</div>;

  return (
    <div className="p-8 max-w-3xl mx-auto space-y-5">
      <h1 className="text-2xl font-semibold">{lead.client_name || lead.client_phone}</h1>
      <div className="card p-6 grid grid-cols-2 gap-4 text-sm">
        <Field label="Intent" value={lead.intent} />
        <Field label="Status" value={lead.status.replace("_", " ")} />
        <Field label="Source" value={lead.source} />
        <Field label="Area" value={lead.preferred_location || "—"} />
        <Field label="Type" value={lead.property_type || "—"} />
        <Field label="Budget" value={lead.budget_max?.toLocaleString() || "—"} />
        <Field label="Created" value={new Date(lead.created_at).toLocaleString()} />
        <Field label="Last contacted" value={lead.last_contacted_at
          ? new Date(lead.last_contacted_at).toLocaleString() : "—"} />
      </div>
    </div>
  );
}
function Field({ label, value }) {
  return (
    <div>
      <div className="text-xs text-stone-muted uppercase tracking-wide">{label}</div>
      <div className="text-stone-ink capitalize">{value}</div>
    </div>
  );
}
