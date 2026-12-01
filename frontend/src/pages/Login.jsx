import { useState } from "react";
import api from "../lib/api";
import { useAuth } from "../store/auth";

export default function Login() {
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({ email: "", password: "", full_name: "", business_name: "" });
  const { login } = useAuth();
  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  const submit = async (e) => {
    e.preventDefault();
    try {
      const { data } = await api.post(`/auth/${mode}`, form);
      login(data.access_token, data.user, data.tenant);
    } catch (err) { alert(err.response?.data?.detail || "Failed"); }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-stone-bg p-6">
      <div className="card w-full max-w-md p-8 space-y-5">
        <div>
          <div className="flex items-center gap-2 mb-2">
            <div className="w-8 h-8 rounded-md bg-teal text-white flex items-center justify-center font-bold">E</div>
            <span className="font-semibold text-xl">EstateFlow AI</span>
          </div>
          <p className="text-sm text-stone-muted">
            {mode === "login" ? "Sign in to your workspace" : "Start your 14-day free trial"}
          </p>
        </div>

        <form onSubmit={submit} className="space-y-3">
          {mode === "signup" && (
            <>
              <div>
                <label className="label">Full name</label>
                <input className="input" value={form.full_name} onChange={set("full_name")} required />
              </div>
              <div>
                <label className="label">Business name</label>
                <input className="input" value={form.business_name} onChange={set("business_name")} required />
              </div>
            </>
          )}
          <div>
            <label className="label">Email</label>
            <input type="email" className="input" value={form.email} onChange={set("email")} required />
          </div>
          <div>
            <label className="label">Password</label>
            <input type="password" className="input" value={form.password} onChange={set("password")} required />
          </div>
          <button className="btn-primary w-full">{mode === "login" ? "Sign in" : "Create account"}</button>
        </form>

        <div className="text-center text-sm text-stone-muted">
          {mode === "login" ? "New here?" : "Have an account?"}{" "}
          <button onClick={() => setMode(mode === "login" ? "signup" : "login")}
                  className="text-teal font-medium hover:underline">
            {mode === "login" ? "Create an account" : "Sign in"}
          </button>
        </div>
      </div>
    </div>
  );
}
