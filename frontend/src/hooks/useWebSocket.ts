import { useState, useEffect, useRef, useCallback } from 'react';

export function useWebSocket() {
  const [data, setData] = useState<any>(null);
  const [status, setStatus] = useState<'connecting' | 'connected' | 'disconnected'>('connecting');
  const wsRef = useRef<WebSocket | null>(null);
  const reconnectTimeoutRef = useRef<NodeJS.Timeout | null>(null);
  const reconnectAttemptRef = useRef(0);
  const MAX_RECONNECT_ATTEMPTS = 10;

  const getWsUrl = useCallback(() => {
    // 1. Use explicit env var if set
    if (process.env.NEXT_PUBLIC_WS_URL && process.env.NEXT_PUBLIC_WS_URL !== '') {
      return process.env.NEXT_PUBLIC_WS_URL;
    }

    // 2. Derive from API URL if set
    if (process.env.NEXT_PUBLIC_API_URL && process.env.NEXT_PUBLIC_API_URL !== '') {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL.replace(/\/api$/, '');
      const wsProtocol = apiUrl.startsWith('https') ? 'wss' : 'ws';
      const wsHost = apiUrl.replace(/^https?:\/\//, '');
      return `${wsProtocol}://${wsHost}/ws/dashboard`;
    }

    // 3. Derive from current page origin (works in any deployment)
    if (typeof window !== 'undefined') {
      const wsProtocol = window.location.protocol === 'https:' ? 'wss' : 'ws';
      return `${wsProtocol}://${window.location.host}/ws/dashboard`;
    }

    // 4. Fallback to localhost for development
    return 'ws://localhost:8080/ws/dashboard';
  }, []);

  const connect = useCallback(() => {
    const wsUrl = getWsUrl();
    console.log(`[WS] Connecting to: ${wsUrl} (attempt ${reconnectAttemptRef.current + 1})`);
    setStatus('connecting');

    try {
      const ws = new WebSocket(wsUrl);
      wsRef.current = ws;

      ws.onopen = () => {
        console.log('[WS] Connected');
        setStatus('connected');
        reconnectAttemptRef.current = 0;
      };

      ws.onmessage = (event) => {
        try {
          const parsed = JSON.parse(event.data);
          setData(parsed);
        } catch (e) {
          console.warn('[WS] Failed to parse message:', e);
        }
      };

      ws.onerror = (error) => {
        console.warn('[WS] Error:', error);
      };

      ws.onclose = (event) => {
        console.log(`[WS] Closed (code: ${event.code})`);
        setStatus('disconnected');
        wsRef.current = null;

        // Auto-reconnect with exponential backoff
        if (reconnectAttemptRef.current < MAX_RECONNECT_ATTEMPTS) {
          const delay = Math.min(1000 * Math.pow(2, reconnectAttemptRef.current), 30000);
          console.log(`[WS] Reconnecting in ${delay}ms...`);
          reconnectTimeoutRef.current = setTimeout(() => {
            reconnectAttemptRef.current += 1;
            connect();
          }, delay);
        }
      };
    } catch (e) {
      console.error('[WS] Connection failed:', e);
      setStatus('disconnected');
    }
  }, [getWsUrl]);

  useEffect(() => {
    connect();

    return () => {
      if (reconnectTimeoutRef.current) {
        clearTimeout(reconnectTimeoutRef.current);
      }
      if (wsRef.current) {
        wsRef.current.close();
      }
    };
  }, [connect]);

  return { data, status };
}
