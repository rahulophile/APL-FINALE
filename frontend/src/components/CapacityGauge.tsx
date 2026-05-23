"use client";
import { useWebSocket } from '@/hooks/useWebSocket';

export default function CapacityGauge() {
  const { data } = useWebSocket();

  if (!data) return null;

  let totalCapacity = 0;
  let totalCount = 0;

  Object.values(data.zones || {}).forEach((z: any) => {
    totalCapacity += z.capacity;
    totalCount += z.current_count;
  });

  const percentage = totalCapacity === 0 ? 0 : Math.round((totalCount / totalCapacity) * 100);
  const color = percentage > 90 ? 'var(--google-red)' : percentage > 75 ? 'var(--google-yellow)' : 'var(--google-green)';

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', width: '100%' }}>
      <h3 style={{ fontSize: '1rem', fontWeight: '700', marginBottom: '16px', color: 'var(--text-secondary)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
        Total Stadium Capacity
      </h3>
      
      {/* Simple Circular Progress representation */}
      <div style={{ 
        position: 'relative', 
        width: '120px', 
        height: '120px', 
        borderRadius: '50%', 
        background: `conic-gradient(${color} ${percentage}%, rgba(255,255,255,0.05) ${percentage}%)`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        boxShadow: `0 0 24px ${color}30`
      }}>
        <div style={{
          position: 'absolute',
          width: '90px',
          height: '90px',
          background: 'var(--bg-card)',
          borderRadius: '50%',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center'
        }}>
          <span style={{ fontSize: '1.8rem', fontWeight: '800', color: 'var(--text-primary)' }}>{percentage}%</span>
        </div>
      </div>
      
      <div style={{ marginTop: '16px', fontWeight: '600', color: 'var(--text-secondary)' }}>
        <span style={{ color: 'var(--text-primary)' }}>{totalCount}</span> / {totalCapacity}
      </div>
    </div>
  );
}
