import { useAuth } from "../store/auth";
import api from "../lib/api";

export default function Settings() {
  const { tenant, user } = useAuth();
  const upgrade = async () => {
    try {
      const { data } = await api.post("/billing/checkout");
      window.location.href = data.checkout_url;
    } catch (e) { alert(e.response?.data?.detail || "Billing not configured"); }
  };

  return (
    <div className="p-8 max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-semibold">Settings</h1>

      <div className="card p-6 space-y-2">
        <div className="text-sm font-medium text-stone-ink2">Account</div>
        <div className="text-sm">{user?.full_name} · {user?.email}</div>
        <div className="text-xs text-stone-muted">Workspace: {tenant?.name} ({tenant?.slug})</div>
      </div>

      <div className="card p-6">
        <div className="text-sm font-medium text-stone-ink2 mb-2">Plan</div>
        <div className="flex items-center justify-between">
          <div>
            <div className="text-lg capitalize font-semibold">{tenant?.plan}</div>
            <div className="text-xs text-stone-muted">14-day free trial on signup</div>
          </div>
          {tenant?.plan !== "pro" && (
            <button onClick={upgrade} className="btn-primary">Upgrade to Pro — $79/mo</button>
          )}
        </div>
      </div>
    </div>
  );
}
