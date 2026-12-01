export default function AIDot({ label = "AI" }) {
  return (
    <span className="inline-flex items-center gap-1.5 text-xs text-teal-dark bg-teal-light px-2 py-0.5 rounded-md font-medium">
      <span className="w-1.5 h-1.5 bg-teal rounded-full" />{label}
    </span>
  );
}
