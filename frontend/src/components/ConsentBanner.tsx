"use client";

import { useState, useEffect } from "react";

export default function ConsentBanner() {
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    if (!localStorage.getItem("cookieConsent")) {
      setIsVisible(true);
    }
  }, []);

  const handleAccept = () => {
    localStorage.setItem("cookieConsent", "true");
    setIsVisible(false);
  };

  if (!isVisible) return null;

  return (
    <div style={{
      position: "fixed",
      bottom: "24px",
      left: "50%",
      transform: "translateX(-50%)",
      zIndex: 9999,
      width: "90%",
      maxWidth: "600px"
    }}>
      <div className="glass-panel" style={{ display: "flex", flexDirection: "column", gap: "16px" }}>
        <div>
          <h3 style={{ fontSize: "1.1rem", fontWeight: "600", marginBottom: "8px" }}>Your Privacy Choices</h3>
          <p style={{ fontSize: "0.85rem", color: "var(--text-secondary)" }}>
            We use strictly necessary cookies to ensure secure authentication. We do not use third-party tracking cookies.
            By continuing, you agree to our GDPR-compliant Data Policy.
          </p>
        </div>
        <div style={{ display: "flex", justifyContent: "flex-end", gap: "12px" }}>
          <button className="btn-primary" onClick={handleAccept}>Accept Necessary</button>
        </div>
      </div>
    </div>
  );
}
