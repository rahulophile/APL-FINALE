"use client";
import { useWebSocket } from '@/hooks/useWebSocket';
import { useEffect, useRef } from 'react';

export default function AgentFeed() {
  const { data } = useWebSocket();
  const feedRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (feedRef.current) {
      feedRef.current.scrollTop = feedRef.current.scrollHeight;
    }
  }, [data?.recent_actions]);

  if (!data) return <div style={{ color: "var(--text-secondary)", height: "100%", display: "flex", alignItems: "center", justifyContent: "center" }}>Connecting to Swarm...</div>;

  const actions = data.recent_actions || [];

  return (
    <div 
      ref={feedRef}
      style={{ 
        display: 'flex', 
        flexDirection: 'column', 
        height: '100%', 
        overflowY: 'auto',
        gap: '12px',
        paddingRight: '8px'
      }}
    >
      {actions.length === 0 && (
        <div style={{ color: "var(--text-secondary)", fontSize: "0.9rem", fontStyle: "italic", textAlign: "center", marginTop: "20px" }}>
          No recent agent activity.
        </div>
      )}
      
      {actions.map((action: any, i: number) => {
        const isOrchestrator = action.agent === 'orchestrator';
        const isUser = action.agent === 'user';
        
        let bgColor = 'rgba(255, 255, 255, 0.03)';
        let borderColor = 'rgba(255, 255, 255, 0.1)';
        let icon = '🤖';
        
        if (isOrchestrator) {
          borderColor = 'var(--google-blue)';
          bgColor = 'rgba(66, 133, 244, 0.1)';
          icon = '🧠';
        } else if (isUser) {
          borderColor = 'var(--google-green)';
          bgColor = 'rgba(52, 168, 83, 0.1)';
          icon = '👤';
        } else if (action.agent === 'security_sentinel') {
          borderColor = 'var(--google-red)';
          bgColor = 'rgba(234, 67, 53, 0.1)';
          icon = '🛡️';
        } else if (action.agent === 'weather_agent') {
          borderColor = 'var(--google-yellow)';
          bgColor = 'rgba(251, 188, 5, 0.1)';
          icon = '⛅';
        } else if (action.agent === 'crowd_flow') {
          borderColor = '#20C997';
          bgColor = 'rgba(32, 201, 151, 0.1)';
          icon = '🌊';
        }

        const timeString = new Date(action.timestamp).toLocaleTimeString();

        const formatDetails = (details: any) => {
          if (!details) return "No details provided.";
          if (details.command) return `"${details.command}"`;
          if (details.response) return details.response;
          
          // Fallback for other agent actions: map values into a sentence
          const vals = Object.values(details).filter(v => typeof v === 'string' || typeof v === 'number');
          if (vals.length > 0) return vals.join(' • ');
          
          return "Action executed.";
        };

        return (
          <div key={i} className="slide-up" style={{ 
            background: bgColor, 
            borderLeft: `3px solid ${borderColor}`,
            padding: '12px 16px',
            borderRadius: '0 8px 8px 0',
            fontSize: '0.85rem'
          }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '6px' }}>
              <strong style={{ display: 'flex', alignItems: 'center', gap: '6px', color: 'var(--text-primary)' }}>
                {icon} {action.agent.replace('_', ' ').toUpperCase()}
              </strong>
              <span style={{ color: 'var(--text-secondary)', fontSize: '0.75rem' }}>{timeString}</span>
            </div>
            
            <div style={{ color: 'var(--text-secondary)', marginBottom: '4px', fontWeight: 600, fontSize: '0.75rem', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
              {action.action.replace(/_/g, ' ')}
            </div>
            
            <div style={{ 
              color: 'var(--text-primary)',
              lineHeight: '1.5',
              fontSize: '0.9rem',
              opacity: 0.9
            }}>
              {formatDetails(action.details)}
            </div>
          </div>
        );
      })}
    </div>
  );
}
