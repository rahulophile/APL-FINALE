"use client";
import React, { useState } from 'react';
import { AlertTriangle, Map, PhoneCall, ShieldAlert } from 'lucide-react';

export default function EmergencyPage() {
  const [isEvacuating, setIsEvacuating] = useState(false);
  const alerts = [
    { zone: 'B', type: 'Medical', time: '2 mins ago', status: 'Units Dispatched' },
    { zone: 'C', type: 'Overcrowding Risk', time: 'Just now', status: 'Analyzing...' }
  ];

  return (
    <div style={{ padding: '40px', maxWidth: '1200px', margin: '0 auto', animation: 'fadeIn 0.5s ease' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
        <div>
          <h2 style={{ fontSize: '2rem', fontWeight: '800', display: 'flex', alignItems: 'center', gap: '12px', color: 'var(--text-primary)', margin: 0 }}>
            <ShieldAlert size={32} color="var(--google-red)" />
            Emergency Response & Evacuation
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: '1.1rem', marginTop: '8px' }}>Manage active threats, medical emergencies, and automated evacuation routing.</p>
        </div>
        <button 
          className="btn-danger" 
          disabled={isEvacuating}
          style={{ opacity: isEvacuating ? 0.7 : 1 }}
          onClick={async () => {
            setIsEvacuating(true);
            const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000/api';
            try {
              await fetch(`${apiUrl}/simulator/scenario?scenario=evacuation`, {
                method: 'POST',
                headers: { 'Authorization': 'Bearer mock_admin_token' }
              });
              setTimeout(() => setIsEvacuating(false), 2000);
            } catch (e) {
              console.error(e);
              setIsEvacuating(false);
            }
          }}
        >
          {isEvacuating ? 'Initiating...' : 'Initiate Full Evacuation'}
        </button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1.2fr 1fr', gap: '32px' }}>
        
        {/* Main Evacuation Map / Routes */}
        <div className="glass-panel" style={{ padding: '32px' }}>
          <h3 style={{ fontSize: '1.25rem', fontWeight: '700', marginBottom: '24px', display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--google-blue)' }}>
            <Map size={24} />
            Evacuation Corridors
          </h3>
          <div style={{ 
            height: '400px', 
            background: 'rgba(0,0,0,0.3)', 
            borderRadius: '16px', 
            border: '1px dashed var(--border-color)',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            position: 'relative'
          }}>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '24px', fontWeight: '600' }}>Interactive routing map (Waiting for GIS Data)</p>
            <div style={{ display: 'flex', gap: '16px' }}>
              <div style={{ padding: '12px 24px', background: 'rgba(52, 168, 83, 0.1)', border: '1px solid var(--google-green)', borderRadius: '8px', color: 'var(--google-green)', fontWeight: '600' }}>
                Gate 1: Clear
              </div>
              <div style={{ padding: '12px 24px', background: 'rgba(234, 67, 53, 0.1)', border: '1px solid var(--google-red)', borderRadius: '8px', color: 'var(--google-red)', fontWeight: '600' }}>
                Gate 2: Blocked
              </div>
              <div style={{ padding: '12px 24px', background: 'rgba(52, 168, 83, 0.1)', border: '1px solid var(--google-green)', borderRadius: '8px', color: 'var(--google-green)', fontWeight: '600' }}>
                Gate 3: Clear
              </div>
            </div>
          </div>
        </div>

        {/* Active Alerts Panel */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '32px' }}>
          
          <div className="glass-panel" style={{ padding: '32px' }}>
            <h3 style={{ fontSize: '1.25rem', fontWeight: '700', marginBottom: '24px', display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--google-yellow)' }}>
              <AlertTriangle size={24} />
              Active Alerts
            </h3>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
              {alerts.map((alert, i) => (
                <div key={i} style={{ padding: '20px', background: 'rgba(255,255,255,0.03)', borderRadius: '12px', borderLeft: `4px solid ${alert.type === 'Medical' ? 'var(--google-red)' : 'var(--google-yellow)'}` }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '12px' }}>
                    <span style={{ fontWeight: '700' }}>Zone {alert.zone} - {alert.type}</span>
                    <span style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', fontWeight: '600' }}>{alert.time}</span>
                  </div>
                  <span style={{ fontSize: '0.85rem', padding: '6px 12px', background: 'rgba(255,255,255,0.1)', borderRadius: '6px', fontWeight: '600' }}>{alert.status}</span>
                </div>
              ))}
            </div>
          </div>

          <div className="glass-panel" style={{ padding: '32px' }}>
            <h3 style={{ fontSize: '1.25rem', fontWeight: '700', marginBottom: '24px', display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--google-blue)' }}>
              <PhoneCall size={24} />
              Quick Dispatch
            </h3>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
              <button className="btn-primary" style={{ background: 'transparent', border: '1px solid var(--google-red)', color: 'var(--google-red)', width: '100%', boxShadow: 'none' }} onClick={() => alert('Medical team dispatched.')}>
                Dispatch Medical Team
              </button>
              <button className="btn-primary" style={{ background: 'transparent', border: '1px solid var(--google-yellow)', color: 'var(--google-yellow)', width: '100%', boxShadow: 'none' }} onClick={() => alert('Security team deployed.')}>
                Deploy Security Squad
              </button>
            </div>
          </div>

        </div>

      </div>
    </div>
  );
}
