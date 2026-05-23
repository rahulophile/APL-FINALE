import { useState, useEffect } from 'react';

export function useWebSocket() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    const wsUrl = process.env.NEXT_PUBLIC_WS_URL || "ws://localhost:8080/ws/dashboard";
    const ws = new WebSocket(wsUrl);

    ws.onmessage = (event) => {
      try {
        const parsed = JSON.parse(event.data);
        setData(parsed);
      } catch (e) {}
    };

    return () => {
      ws.close();
    };
  }, []);

  return { data };
}
