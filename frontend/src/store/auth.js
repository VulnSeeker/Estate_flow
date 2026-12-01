import { create } from "zustand";

export const useAuth = create((set) => ({
  token: localStorage.getItem("ef_token") || null,
  user: JSON.parse(localStorage.getItem("ef_user") || "null"),
  tenant: JSON.parse(localStorage.getItem("ef_tenant") || "null"),
  login: (token, user, tenant) => {
    localStorage.setItem("ef_token", token);
    localStorage.setItem("ef_user", JSON.stringify(user));
    localStorage.setItem("ef_tenant", JSON.stringify(tenant));
    set({ token, user, tenant });
  },
  logout: () => {
    ["ef_token", "ef_user", "ef_tenant"].forEach((k) => localStorage.removeItem(k));
    set({ token: null, user: null, tenant: null });
  },
}));
