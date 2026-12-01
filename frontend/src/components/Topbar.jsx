import { useAuth } from "../store/auth";

export default function Topbar() {
  const { logout, user } = useAuth();
  return (
    <header className="h-14 bg-stone-surface border-b border-stone-border px-6 flex items-center justify-between">
      <div className="text-sm text-stone-muted">Welcome back, {user?.full_name?.split(" ")[0]}</div>
      <button onClick={logout} className="text-sm text-stone-ink2 hover:text-stone-ink">Sign out</button>
    </header>
  );
}
