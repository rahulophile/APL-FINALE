"use client";
import { useWebSocket } from '@/hooks/useWebSocket';

export default function StadiumHeatmap() {
  const { data } = useWebSocket();

  if (!data) return <div style={{ height: "100%", display: "flex", alignItems: "center", justifyContent: "center", color: "var(--text-secondary)" }}>Connecting to Stadium Digital Twin...</div>;

  // We will position the zones around the oval manually
  const getZonePosition = (zoneName: string) => {
    switch (zoneName) {
      case 'zone_n': return { top: '10%', left: '50%', transform: 'translateX(-50%)' };
      case 'zone_s': return { bottom: '10%', left: '50%', transform: 'translateX(-50%)' };
      case 'zone_e': return { top: '50%', right: '10%', transform: 'translateY(-50%)' };
      case 'zone_w': return { top: '50%', left: '10%', transform: 'translateY(-50%)' };
      default: return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)' };
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'RED': return 'var(--google-red)';
      case 'YELLOW': return 'var(--google-yellow)';
      default: return 'var(--google-green)';
    }
  };

  const getStatusBackground = (status: string) => {
    switch (status) {
      case 'RED': return 'rgba(234, 67, 53, 0.2)';
      case 'YELLOW': return 'rgba(251, 188, 5, 0.2)';
      default: return 'rgba(52, 168, 83, 0.2)';
    }
  };

  return (
    <div style={{ height: '100%', width: '100%', position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <div className="cricket-oval">
        <div className="cricket-pitch"></div>
        <div className="cricket-crease" style={{ top: '35%' }}></div>
        <div className="cricket-crease" style={{ bottom: '35%' }}></div>
        
        {/* Render Zones */}
        {Object.entries(data.zones || {}).map(([zone, info]: any) => {
          const pos = getZonePosition(zone);
          const color = getStatusColor(info.status);
          const bg = getStatusBackground(info.status);
          const densityPct = Math.round((info.current_count / info.capacity) * 100);

          return (
            <div 
              key={zone} 
              style={{ 
                position: 'absolute',
                ...pos,
                background: bg,
                backdropFilter: 'blur(8px)',
                border: `2px solid ${color}`,
                boxShadow: `0 0 20px ${bg}`,
                padding: '12px 20px',
                borderRadius: '16px',
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
                transition: 'all 0.5s ease',
                zIndex: 10
              }}
            >
              <h4 style={{ fontSize: '0.9rem', fontWeight: '700', textTransform: 'uppercase', letterSpacing: '0.05em', margin: 0 }}>
                {zone.replace('_', ' ')}
              </h4>
              <p style={{ fontSize: '1.5rem', fontWeight: '800', margin: '4px 0', color: color }}>
                {densityPct}%
              </p>
              <p style={{ color: 'var(--text-secondary)', fontSize: '0.75rem', margin: 0, fontWeight: '600' }}>
                {info.current_count} / {info.capacity}
              </p>
            </div>
          );
        })}
      </div>
    </div>
  );
}
