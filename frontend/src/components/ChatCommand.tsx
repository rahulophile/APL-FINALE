import { useState } from 'react';
import { useAgents } from '@/hooks/useAgents';
import { Send } from 'lucide-react';

export default function ChatCommand() {
  const [input, setInput] = useState("");
  const { sendCommand, loading, response } = useAgents();

  const handleSend = () => {
    if (!input) return;
    sendCommand(input);
    setInput("");
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '12px', height: '100%' }}>
      <div style={{ flex: 1, overflowY: 'auto', background: 'rgba(0,0,0,0.2)', padding: '12px', borderRadius: '8px', minHeight: '120px' }}>
        {loading ? <p className="pulse-red" style={{color: 'var(--color-blue)', animation: 'pulse 1.5s infinite'}}>Agent Orchestrator is thinking...</p> : 
         response ? <p style={{ whiteSpace: 'pre-wrap', fontSize: '0.9rem' }}>{response}</p> : 
         <p style={{ color: 'var(--text-secondary)' }}>Ask the Orchestrator agent a question... (e.g. "What is the density in Zone B?")</p>}
      </div>
      <div style={{ display: 'flex', gap: '8px' }}>
        <input 
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && handleSend()}
          placeholder="Command Orchestrator..."
          style={{ flex: 1, padding: '12px', borderRadius: '8px', border: '1px solid var(--border-color)', background: 'transparent', color: 'white' }}
        />
        <button className="btn-primary" onClick={handleSend} disabled={loading}>
          <Send size={18} />
        </button>
      </div>
    </div>
  );
}
