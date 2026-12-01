import { useEffect, useState } from "react";
import api from "../lib/api";

export default function Properties() {
  const [items, setItems] = useState([]);
  const [form, setForm] = useState({
    title: "", property_type: "house", purpose: "sale", price: "", location_city: "Lahore",
    location_society: "", size_value: "", size_unit: "marla",
  });

  const load = () => api.get("/properties").then((r) => setItems(r.data));
  useEffect(() => { load(); }, []);

  const add = async (e) => {
    e.preventDefault();
    await api.post("/properties", {
      ...form, price: parseFloat(form.price), size_value: parseFloat(form.size_value) || null,
    });
    setForm({ ...form, title: "", price: "", location_society: "", size_value: "" });
    load();
  };
  const verify = async (id) => { await api.post(`/properties/${id}/verify`); load(); };

  return (
    <div className="p-8 max-w-6xl mx-auto space-y-6">
      <h1 className="text-2xl font-semibold">Properties</h1>

      <form onSubmit={add} className="card p-5 grid grid-cols-1 md:grid-cols-4 gap-3">
        <input className="input md:col-span-2" placeholder="Title" value={form.title}
               onChange={(e) => setForm({ ...form, title: e.target.value })} required />
        <select className="input" value={form.property_type}
                onChange={(e) => setForm({ ...form, property_type: e.target.value })}>
          <option>house</option><option>plot</option><option>apartment</option><option>commercial</option>
        </select>
        <select className="input" value={form.purpose}
                onChange={(e) => setForm({ ...form, purpose: e.target.value })}>
          <option>sale</option><option>rent</option>
        </select>
        <input className="input" type="number" placeholder="Price (PKR)" value={form.price}
               onChange={(e) => setForm({ ...form, price: e.target.value })} required />
        <input className="input" placeholder="City" value={form.location_city}
               onChange={(e) => setForm({ ...form, location_city: e.target.value })} required />
        <input className="input" placeholder="Society / Phase" value={form.location_society}
               onChange={(e) => setForm({ ...form, location_society: e.target.value })} />
        <div className="flex gap-2">
          <input className="input" type="number" placeholder="Size" value={form.size_value}
                 onChange={(e) => setForm({ ...form, size_value: e.target.value })} />
          <select className="input" value={form.size_unit}
                  onChange={(e) => setForm({ ...form, size_unit: e.target.value })}>
            <option>marla</option><option>kanal</option><option>sqft</option>
          </select>
        </div>
        <button className="btn-primary">Add property</button>
      </form>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {items.map((p) => (
          <div key={p.id} className="card p-5 space-y-2">
            <div className="flex items-center justify-between">
              <div className="font-medium text-stone-ink">{p.title}</div>
              {p.is_availability_confirmed
                ? <span className="text-xs px-2 py-0.5 rounded-md bg-forest-light text-forest">Verified</span>
                : <span className="text-xs px-2 py-0.5 rounded-md bg-amber-light text-amber">Unverified</span>}
            </div>
            <div className="text-sm text-stone-muted">{p.location_society || p.location_city}</div>
            <div className="font-mono text-lg text-stone-ink">{p.price.toLocaleString()}</div>
            {!p.is_availability_confirmed && (
              <button onClick={() => verify(p.id)} className="btn-ghost text-sm w-full">Mark verified</button>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
