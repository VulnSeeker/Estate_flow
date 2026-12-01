export default function StatCard({ label, value, accent = "teal" }) {
  const colors = { teal: "bg-teal", amber: "bg-amber", forest: "bg-forest" };
  return (
    <div className="card p-5">
      <div className={`w-1.5 h-6 ${colors[accent]} rounded-full mb-3`} />
      <div className="text-xs uppercase tracking-wide text-stone-muted">{label}</div>
      <div className="text-2xl font-semibold text-stone-ink mt-1 font-mono">{value}</div>
    </div>
  );
}
