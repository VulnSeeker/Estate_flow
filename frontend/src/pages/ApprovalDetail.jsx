import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../lib/api";

export default function ApprovalDetail() {
  const { id } = useParams();
  const nav = useNavigate();
  const [a, setA] = useState(null);
  const [edited, setEdited] = useState("");
  const [note, setNote] = useState("");

  useEffect(() => {
    api.get("/approvals").then((r) => setA(r.data.find((x) => x.id === id)));
  }, [id]);

  if (!a) return <div className="p-8 text-stone-muted">Loading…</div>;

  const approve = async () => {
    const body = { edited_payload: null };
    if (edited.trim()) {
      try { body.edited_payload = JSON.parse(edited); }
      catch { alert("Invalid JSON"); return; }
    }
    await api.post(`/approvals/${id}/approve`, body);
    nav("/approvals");
  };
  const reject = async () => {
    await api.post(`/approvals/${id}/reject`, { note });
    nav("/approvals");
  };

  return (
    <div className="p-8 max-w-3xl mx-auto space-y-5">
      <div>
        <h1 className="text-2xl font-semibold">{a.title}</h1>
        <p className="text-sm text-stone-muted mt-1">{a.type.replace(/_/g, " ")}</p>
      </div>

      <div className="card p-5">
        <div className="text-sm font-medium text-stone-ink2 mb-2">AI's proposed action</div>
        <pre className="bg-stone-bg rounded-md p-4 text-xs font-mono overflow-auto text-stone-ink">
          {JSON.stringify(a.proposed_payload, null, 2)}
        </pre>
      </div>

      <div className="card p-5 space-y-3">
        <div>
          <label className="label">Edit payload before approving (optional JSON)</label>
          <textarea className="input font-mono text-xs h-32" value={edited}
                    onChange={(e) => setEdited(e.target.value)} placeholder='{"matches":[...]}' />
        </div>
        <div>
          <label className="label">Rejection note</label>
          <input className="input" value={note} onChange={(e) => setNote(e.target.value)} />
        </div>
      </div>

      <div className="flex gap-3">
        <button onClick={approve}
                className="px-5 py-2.5 rounded-lg bg-forest text-white font-medium hover:bg-forest/90">
          Approve & execute
        </button>
        <button onClick={reject}
                className="px-5 py-2.5 rounded-lg bg-white border border-stone-border text-stone-ink hover:bg-stone-bg">
          Reject
        </button>
      </div>
    </div>
  );
}
