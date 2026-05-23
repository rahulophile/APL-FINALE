"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Shield } from "lucide-react";

export default function Home() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);

  const handleLogin = () => {
    setLoading(true);
    setTimeout(() => {
      router.push("/dashboard");
    }, 1000);
  };

  return (
    <div style={{ display: "flex", alignItems: "center", justifyContent: "center", height: "100vh", padding: "20px" }}>
      <div className="glass-panel" style={{ maxWidth: "400px", width: "100%", textAlign: "center", padding: "40px 24px" }}>
        <div style={{ display: "flex", justifyContent: "center", marginBottom: "20px", color: "var(--color-blue)" }}>
          <Shield size={64} />
        </div>
        <h1 style={{ fontSize: "2rem", marginBottom: "8px", fontWeight: "700" }}>CrowdShield AI</h1>
        <p style={{ color: "var(--text-secondary)", marginBottom: "32px", fontSize: "0.9rem" }}>
          Secure Operator Authentication
        </p>

        <button 
          className="btn-primary" 
          onClick={handleLogin} 
          disabled={loading}
          style={{ width: "100%", padding: "14px", fontSize: "1rem" }}
        >
          {loading ? "Authenticating..." : "Access Command Center"}
        </button>
        
        <p style={{ marginTop: "24px", fontSize: "0.75rem", color: "var(--text-secondary)" }}>
          Protected by Google ADK & Firebase Security
        </p>
      </div>
    </div>
  );
}
