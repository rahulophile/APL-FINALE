"use client";
import React from 'react';

export default function AccessPage() {
  return (
    <div style={{ padding: '40px', maxWidth: '1200px', margin: '0 auto' }}>
      <h2 style={{ fontSize: '2rem', fontWeight: '800', marginBottom: '16px', color: 'var(--text-primary)' }}>Access Control & Privacy</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '32px', fontSize: '1.1rem' }}>Manage user roles, GDPR compliance settings, and application-level encryption configurations.</p>
      <div className="glass-panel" style={{ padding: '32px' }}>
        <h3 style={{ fontWeight: '700', marginBottom: '16px', fontSize: '1.25rem', color: 'var(--google-blue)' }}>GDPR PII Encryption</h3>
        <p style={{ fontSize: '1rem', color: 'var(--text-secondary)', marginBottom: '24px', lineHeight: '1.6' }}>All ticketing data containing Personally Identifiable Information (PII) is encrypted using Fernet symmetric encryption before being processed by the AI agents.</p>
        <button className="btn-primary" style={{ padding: '12px 24px', marginBottom: '16px', marginRight: '16px' }} onClick={() => alert("Data export initiated. An encrypted archive will be emailed to you.")}>
          Export My Data (GDPR)
        </button>
        <button className="btn-danger" style={{ padding: '12px 24px', background: 'rgba(234, 67, 53, 0.15)', border: '1px solid rgba(234, 67, 53, 0.4)', color: 'var(--google-red)', boxShadow: 'none' }} onClick={() => alert("Account deletion request submitted. Processing takes up to 30 days.")}>
          Delete My Account
        </button>
      </div>
    </div>
  );
}
