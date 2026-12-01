import { useState } from "react";
import api from "../lib/api";

export default function Inbox() {
  const [phone, setPhone] = useState("+923001234567");
  const [text, setText] = useState("");
  const [log, setLog] = useState([]);

  const send = async () => {
    if (!text.trim()) return;
    const { data } = await api.post("/conversations/inbound", {
      channel: "manual", client_phone: phone, content: text,
    });
    setLog((l) => [...l, { from: "client", text }]);
    const r = data.result;
    if (r.reply) setLog((l) => [...l, { from: "ai", text: r.reply }]);
    if (r.reply_preview) setLog((l) => [...l, { from: "system", text: `⏳ ${r.reply_preview}` }]);
    setText("");
  };

  return (
    <div className="p-8 max-w-3xl mx-auto space-y-5">
      <div>
        <h1 className="text-2xl font-semibold">AI Inbox</h1>
        <p className="text-sm text-stone-muted mt-1">Test how your AI handles a real client.</p>
      </div>

      <div>
        <label className="label">Client phone</label>
        <input className="input" value={phone} onChange={(e) => setPhone(e.target.value)} />
      </div>

      <div className="card p-4 h-96 overflow-auto space-y-2">
        {log.length === 0 && (
          <div className="text-sm text-stone-muted text-center py-16">
            Try: "I need a 10 marla house in DHA Lahore under 3 crore"
          </div>
        )}
        {log.map((m, i) => (
          <div key={i} className={`max-w-[80%] px-3 py-2 rounded-lg text-sm ${
            m.from === "client" ? "bg-stone-bg text-stone-ink" :
            m.from === "ai" ? "bg-teal-light text-teal-dark ml-auto" :
            "bg-amber-light text-amber mx-auto text-xs text-center"
          }`}>{m.text}</div>
        ))}
      </div>

      <div className="flex gap-2">
        <input className="input flex-1" value={text} onChange={(e) => setText(e.target.value)}
               onKeyDown={(e) => e.key === "Enter" && send()}
               placeholder="Type client message…" />
        <button onClick={send} className="btn-primary">Send</button>
      </div>
    </div>
  );
}
