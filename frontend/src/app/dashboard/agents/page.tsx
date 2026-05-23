import React from 'react';
import AgentFeed from '@/components/AgentFeed';

export default function AgentsPage() {
  return (
    <div style={{ padding: '40px', maxWidth: '1200px', margin: '0 auto' }}>
      <h2 style={{ fontSize: '2rem', fontWeight: '800', marginBottom: '16px', color: 'var(--text-primary)' }}>Agent Activity</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '32px', fontSize: '1.1rem' }}>Monitor the autonomous actions and decisions made by the CrowdShield AI agents.</p>
      <div className="glass-panel" style={{ padding: '32px' }}>
        <h3 style={{ fontWeight: '700', marginBottom: '24px', fontSize: '1.25rem', color: 'var(--google-blue)', display: 'flex', alignItems: 'center', gap: '8px' }}>
          <span>❖</span> AI Swarm Orchestrator
        </h3>
        <AgentFeed />
      </div>
    </div>
  );
}
