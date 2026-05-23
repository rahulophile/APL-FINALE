import { useState } from 'react';

function getApiUrl(): string {
  if (process.env.NEXT_PUBLIC_API_URL && process.env.NEXT_PUBLIC_API_URL !== '') {
    return process.env.NEXT_PUBLIC_API_URL;
  }
  // Fallback to localhost for development
  return 'http://localhost:8080/api';
}

export function useAgents() {
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState("");

  const sendCommand = async (command: string) => {
    setLoading(true);
    setResponse("");
    try {
      const res = await fetch(`${getApiUrl()}/agents/command`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": "Bearer mock_admin_token"
        },
        body: JSON.stringify({ command })
      });
      const data = await res.json();
      setResponse(data.response);
    } catch (e: any) {
      setResponse("Error communicating with AI orchestrator.");
    } finally {
      setLoading(false);
    }
  };

  return { sendCommand, loading, response };
}
