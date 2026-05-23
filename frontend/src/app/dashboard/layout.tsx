"use client";

import { Shield, LayoutDashboard, Activity, Users, FileText, AlertTriangle } from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  const navItems = [
    { name: "Command Center", path: "/dashboard", icon: <LayoutDashboard size={20} /> },
    { name: "Agent Activity", path: "/dashboard/agents", icon: <Activity size={20} /> },
    { name: "Emergency Response", path: "/dashboard/emergency", icon: <AlertTriangle size={20} /> },
    { name: "Access Control", path: "/dashboard/access", icon: <Users size={20} /> },
    { name: "Privacy & Logs", path: "/privacy", icon: <FileText size={20} /> },
  ];

  return (
    <div style={{ display: "flex", height: "100vh", overflow: "hidden" }}>
      <aside className="glass-panel" style={{ 
        width: "280px", 
        borderLeft: "none", 
        borderTop: "none", 
        borderBottom: "none",
        borderRadius: "0",
        display: "flex",
        flexDirection: "column",
        padding: "24px"
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: "12px", marginBottom: "48px" }}>
          <div style={{ background: "linear-gradient(135deg, var(--google-blue), var(--google-green))", padding: "8px", borderRadius: "12px", color: "white", boxShadow: "0 4px 12px rgba(66, 133, 244, 0.4)" }}>
            <Shield size={24} />
          </div>
          <h2 style={{ fontSize: "1.25rem", fontWeight: "700" }}>CrowdShield</h2>
        </div>

        <nav style={{ display: "flex", flexDirection: "column", gap: "8px", flex: 1 }}>
          {navItems.map((item) => {
            const isActive = pathname === item.path;
            return (
              <Link 
                key={item.name} 
                href={item.path}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "12px",
                  padding: "12px 16px",
                  borderRadius: "8px",
                  color: isActive ? "white" : "var(--text-secondary)",
                  background: isActive ? "rgba(66, 133, 244, 0.15)" : "transparent",
                  fontWeight: isActive ? "600" : "500",
                  transition: "all 0.2s ease"
                }}
              >
                {item.icon}
                {item.name}
              </Link>
            )
          })}
        </nav>

        <div style={{ marginTop: "auto", paddingTop: "24px", borderTop: "1px solid var(--border-color)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "12px" }}>
            <div style={{ width: "32px", height: "32px", borderRadius: "50%", background: "var(--google-blue)" }} />
            <div>
              <p style={{ fontSize: "0.85rem", fontWeight: "600" }}>Admin Operator</p>
              <p style={{ fontSize: "0.75rem", color: "var(--google-green)" }}>Online</p>
            </div>
          </div>
        </div>
      </aside>

      <main style={{ flex: 1, overflowY: "auto", padding: "32px" }}>
        {children}
      </main>
    </div>
  );
}
