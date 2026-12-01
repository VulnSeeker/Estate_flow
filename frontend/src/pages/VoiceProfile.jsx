import { useEffect, useRef, useState } from "react";
import api from "../lib/api";
import { useAuth } from "../store/auth";

export default function VoiceProfile() {
  const { user } = useAuth();
  const [consentText, setConsentText] = useState("");
  const [consented, setConsented] = useState(!!user?.voice_consent_signed_at);
  const [files, setFiles] = useState([]);
  const [status, setStatus] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => { api.get("/voice/consent-text").then((r) => setConsentText(r.data.text)); }, []);

  const signConsent = async () => {
    await api.post("/voice/consent");
    setConsented(true);
  };

  const cloneVoice = async () => {
    if (files.length < 3) return alert("Upload at least 3 samples");
    setLoading(true);
    const fd = new FormData();
    files.forEach((f) => fd.append("samples", f));
    try {
      const { data } = await api.post("/voice/clone", fd,
        { headers: { "Content-Type": "multipart/form-data" } });
      setStatus(`Voice cloning started — voice_id: ${data.voice_id}. Ready in 3–6 hours.`);
    } catch (e) { alert(e.response?.data?.detail || "Failed"); }
    setLoading(false);
  };

  const preview = async () => {
    try {
      const { data } = await api.post("/voice/preview",
        { text: "Hello, this is how I sound when I reply to clients." });
      setPreviewUrl(data.audio_url);
    } catch (e) { alert(e.response?.data?.detail || "Preview failed — have you cloned your voice?"); }
  };

  const revoke = async () => {
    if (!confirm("This deletes your cloned voice within 7 days. Continue?")) return;
    await api.delete("/voice/revoke");
    setStatus("Voice revoked and scheduled for deletion."); setConsented(false);
  };

  return (
    <div className="p-8 max-w-3xl mx-auto space-y-5">
      <div>
        <h1 className="text-2xl font-semibold">My Voice</h1>
        <p className="text-sm text-stone-muted mt-1">
          Train your AI to speak in your voice. Clients hear you — even at 3am.
        </p>
      </div>

      {!consented && (
        <div className="card p-5 space-y-3">
          <div className="text-sm font-medium">Step 1 — Sign consent</div>
          <pre className="bg-stone-bg rounded-md p-4 text-xs whitespace-pre-wrap text-stone-ink2">
            {consentText}
          </pre>
          <button onClick={signConsent} className="btn-primary">I agree — sign consent</button>
        </div>
      )}

      {consented && (
        <>
          <div className="card p-5 space-y-3">
            <div className="text-sm font-medium">Step 2 — Upload voice samples</div>
            <p className="text-xs text-stone-muted">
              30 seconds to 2 minutes per sample, quiet room. Upload 3–10 files.
            </p>
            <input type="file" multiple accept="audio/*"
                   onChange={(e) => setFiles([...e.target.files])}
                   className="block w-full text-sm text-stone-ink2 file:mr-3 file:px-4 file:py-2 file:rounded-lg file:border-0 file:bg-teal file:text-white file:font-medium hover:file:bg-teal-dark" />
            <button onClick={cloneVoice} disabled={loading}
                    className="btn-primary disabled:opacity-50">
              {loading ? "Uploading…" : "Clone my voice"}
            </button>
            {status && <div className="text-xs text-teal-dark bg-teal-light p-3 rounded-md">{status}</div>}
          </div>

          <div className="card p-5 space-y-3">
            <div className="text-sm font-medium">Preview</div>
            <button onClick={preview} className="btn-ghost">Generate preview</button>
            {previewUrl && <audio controls src={previewUrl} className="w-full mt-2" />}
          </div>

          <div className="card p-5 border-amber/40">
            <div className="text-sm font-medium text-amber">Revoke consent</div>
            <p className="text-xs text-stone-muted mt-1">
              Deletes your cloned voice within 7 days. AI will revert to text-only.
            </p>
            <button onClick={revoke}
                    className="mt-3 px-4 py-2 rounded-lg border border-amber text-amber text-sm hover:bg-amber-light">
              Revoke and delete voice
            </button>
          </div>
        </>
      )}
    </div>
  );
}
