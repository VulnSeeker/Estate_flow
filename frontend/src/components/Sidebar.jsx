import { NavLink } from "react-router-dom";
import { useAuth } from "../store/auth";

const items = [
  { to: "/", label: "Dashboard", icon: "◧" },
  { to: "/leads", label: "Leads", icon: "◉" },
  { to: "/properties", label: "Properties", icon: "◈" },
  { to: "/inbox", label: "AI Inbox", icon: "✉" },
  { to: "/approvals", label: "Approvals", icon: "✓" },
  { to: "/voice", label: "My Voice", icon: "◍" },
  { to: "/settings", label: "Settings", icon: "⚙" },
];

export default function Sidebar() {
  const { tenant, user } = useAuth();
  return (
    <aside className="w-64 bg-stone-surface border-r border-stone-border flex flex-col">
      <div className="px-5 py-5 border-b border-stone-border">
        <div className="flex items-center gap-2">
          <div className="w-7 h-7 rounded-md bg-teal text-white flex items-center justify-center font-bold text-sm">E</div>
          <span className="font-semibold text-stone-ink">EstateFlow</span>
        </div>
        <div className="mt-2 text-xs text-stone-muted truncate">{tenant?.name || "Loading…"}</div>
      </div>
      <nav className="flex-1 p-3 space-y-1">
        {items.map((it) => (
          <NavLink
            key={it.to} to={it.to} end={it.to === "/"}
            className={({ isActive }) =>
              `flex items-center gap-3 px-3 py-2 rounded-lg text-sm transition ${
                isActive ? "bg-teal-light text-teal-dark font-medium" : "text-stone-ink2 hover:bg-stone-bg"
              }`}>
            <span className="w-5 text-center opacity-70">{it.icon}</span>
            {it.label}
          </NavLink>
        ))}
      </nav>
      <div className="p-3 border-t border-stone-border">
        <div className="px-3 py-2 text-xs text-stone-muted">{user?.full_name}</div>
        <div className="px-3 text-[11px] text-stone-muted capitalize">{tenant?.plan} plan</div>
      </div>
    </aside>
  );
}
