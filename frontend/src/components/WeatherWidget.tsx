"use client";
import { useWebSocket } from '@/hooks/useWebSocket';

export default function WeatherWidget() {
  const { data } = useWebSocket();

  if (!data || !data.weather) return null;

  const w = data.weather;
  const isSevere = w.wind_kph > 40 || w.temperature_c > 40;
  const badgeClass = isSevere ? 'status-red pulse-red' : 'status-green';

  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: '100%', justifyContent: 'space-between' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h3 style={{ fontSize: '1.1rem', fontWeight: '700', margin: 0, display: "flex", alignItems: "center", gap: "8px" }}>
          <span style={{ color: "var(--google-yellow)" }}>⛅</span> Weather Info
        </h3>
        <span className={`status-badge ${badgeClass}`}>
          {isSevere ? 'SEVERE' : 'CLEAR'}
        </span>
      </div>
      
      <div style={{ display: 'flex', gap: '24px', marginTop: '24px' }}>
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>
          <span style={{ color: 'var(--text-secondary)', fontSize: '0.8rem', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Temperature</span>
          <span style={{ fontSize: '2rem', fontWeight: '800', color: 'var(--text-primary)' }}>{w.temperature_c}°C</span>
        </div>
        <div style={{ width: '1px', background: 'var(--border-color)' }}></div>
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>
          <span style={{ color: 'var(--text-secondary)', fontSize: '0.8rem', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Wind Speed</span>
          <span style={{ fontSize: '2rem', fontWeight: '800', color: 'var(--text-primary)' }}>{w.wind_kph} <span style={{ fontSize: '1rem' }}>km/h</span></span>
        </div>
      </div>
    </div>
  );
}
