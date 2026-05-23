"use client";
import { useState } from 'react';

export default function SimulatorControls() {
  const [activeScenario, setActiveScenario] = useState<string | null>(null);

  const triggerScenario = async (type: string) => {
    setActiveScenario(type);
    
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000/api';
    
    try {
      await fetch(`${apiUrl}/simulator/scenario?scenario=${type}`, { 
        method: 'POST',
        headers: { 'Authorization': 'Bearer mock_admin_token' }
      });
      
      // Auto reset the button visual state after 2s
      setTimeout(() => setActiveScenario(null), 2000);
    } catch (e) {
      console.error("Failed to trigger scenario:", e);
      setActiveScenario(null);
    }
  };

  return (
    <div style={{ display: 'flex', gap: '12px', alignItems: 'center' }}>
      <span style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
        Simulation Control
      </span>
      <button 
        className="btn-primary" 
        onClick={() => triggerScenario('surge')}
        style={{ 
          padding: '8px 20px', 
          fontSize: '0.9rem',
          opacity: activeScenario === 'surge' ? 0.7 : 1,
          transform: activeScenario === 'surge' ? 'scale(0.95)' : 'scale(1)'
        }}
        disabled={activeScenario !== null}
      >
        {activeScenario === 'surge' ? 'Triggering...' : 'Trigger Surge'}
      </button>
      <button 
        className="btn-danger" 
        onClick={() => triggerScenario('evacuation')}
        style={{ 
          padding: '8px 20px', 
          fontSize: '0.9rem',
          opacity: activeScenario === 'evacuation' ? 0.7 : 1,
          transform: activeScenario === 'evacuation' ? 'scale(0.95)' : 'scale(1)'
        }}
        disabled={activeScenario !== null}
      >
        {activeScenario === 'evacuation' ? 'Evacuating...' : 'Trigger Evacuation'}
      </button>
    </div>
  );
}
