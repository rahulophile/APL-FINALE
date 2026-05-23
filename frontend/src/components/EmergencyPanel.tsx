"use client";
import { useWebSocket } from '@/hooks/useWebSocket';

export default function EmergencyPanel() {
  const { data } = useWebSocket();

  if (!data || !data.emergency) return null;

  const level = data.emergency.protocol_level;
  let bg = "var(--google-green)";
  let badgeClass = "status-green";
  
  if (level === 'YELLOW') { bg = "var(--google-yellow)"; badgeClass = "status-yellow"; }
  if (level === 'RED') { bg = "var(--google-red)"; badgeClass = "status-red pulse-red"; }

  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end' }}>
        <span style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
          Threat Level
        </span>
        <span style={{ fontSize: '1.2rem', fontWeight: '800', color: bg }}>
          {level}
        </span>
      </div>
      <div className={badgeClass} style={{ 
        width: '48px', height: '48px', 
        borderRadius: '12px', 
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontSize: '1.5rem',
        boxShadow: `0 4px 16px ${bg}40`
      }}>
        {level === 'GREEN' ? '🛡️' : level === 'YELLOW' ? '⚠️' : '🚨'}
      </div>
    </div>
  );
}
