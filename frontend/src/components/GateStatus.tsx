"use client";
import { useWebSocket } from '@/hooks/useWebSocket';

export default function GateStatus() {
  const { data } = useWebSocket();

  if (!data) return <div style={{ color: "var(--text-secondary)" }}>Connecting...</div>;

  const gates = data.gates || {};

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
      {Object.entries(gates).map(([gate, info]: any) => {
        const isHighTraffic = info.throughput > 100;
        const badgeClass = isHighTraffic ? 'status-red' : info.throughput > 50 ? 'status-yellow' : 'status-green';
        const badgeText = isHighTraffic ? 'HIGH TRAFFIC' : info.throughput > 50 ? 'MODERATE' : 'NORMAL';

        return (
          <div key={gate} style={{ 
            display: 'flex', 
            justifyContent: 'space-between', 
            alignItems: 'center',
            padding: '16px',
            background: 'rgba(0,0,0,0.2)',
            borderRadius: '12px',
            border: '1px solid var(--border-color)'
          }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
              <div style={{ 
                width: '40px', height: '40px', 
                background: 'rgba(255,255,255,0.05)', 
                borderRadius: '8px',
                display: 'flex', alignItems: 'center', justifyContent: 'center',
                fontWeight: '700', fontSize: '1.2rem', color: 'var(--text-primary)'
              }}>
                {gate.replace('gate_', '').toUpperCase()}
              </div>
              <div style={{ display: 'flex', flexDirection: 'column' }}>
                <span style={{ fontWeight: '600' }}>Throughput</span>
                <span style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>
                  {info.throughput} <span style={{ fontSize: '0.7rem' }}>fans/min</span>
                </span>
              </div>
            </div>
            <span className={`status-badge ${badgeClass}`}>{badgeText}</span>
          </div>
        );
      })}
    </div>
  );
}
