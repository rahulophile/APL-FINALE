import React from 'react';

export default function PrivacyPage() {
  return (
    <div style={{ padding: '24px' }}>
      <h2 style={{ fontSize: '1.75rem', fontWeight: 'bold', marginBottom: '16px' }}>Privacy & Logs</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '24px' }}>System audit logs and privacy compliance.</p>
      
      <div style={{ background: 'var(--panel-bg)', padding: '20px', borderRadius: '12px', border: '1px solid var(--border-color)', marginBottom: '24px' }}>
        <h3 style={{ fontWeight: 'bold', marginBottom: '16px' }}>System Audit Trail</h3>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', fontFamily: 'monospace', fontSize: '0.85rem' }}>
          <div style={{ padding: '8px', background: 'rgba(255,255,255,0.03)', borderRadius: '4px' }}>[2026-05-23T15:30:12Z] AUTH: Operator login successful from 192.168.1.5</div>
          <div style={{ padding: '8px', background: 'rgba(255,255,255,0.03)', borderRadius: '4px' }}>[2026-05-23T15:31:05Z] SEC_AGENT: Analyzed Gate 2 video feed. No threats detected.</div>
          <div style={{ padding: '8px', background: 'rgba(255,255,255,0.03)', borderRadius: '4px' }}>[2026-05-23T15:32:10Z] CROWD_AGENT: Zone B density updated to 45%.</div>
          <div style={{ padding: '8px', background: 'rgba(255,255,255,0.03)', borderRadius: '4px' }}>[2026-05-23T15:35:00Z] DB_SYNC: Firestore batch write completed.</div>
        </div>
      </div>
    </div>
  );
}
