import { useEffect, useState } from 'react';

// Keeps only the newest snapshot, so memory does not grow while the stream runs.
export default function useLiveState() {
  const [state, setState] = useState(null);
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    let socket;
    let retry;
    let frame = 0;
    let newest = null;
    let stopped = false;

    const draw = () => {
      frame = 0;
      setState(newest);
    };

    const connect = () => {
      const scheme = window.location.protocol === 'https:' ? 'wss' : 'ws';
      socket = new WebSocket(`${scheme}://${window.location.host}/ws`);
      socket.onopen = () => setConnected(true);
      socket.onmessage = (event) => {
        newest = JSON.parse(event.data);
        if (!frame) frame = requestAnimationFrame(draw);
      };
      socket.onclose = () => {
        if (stopped) return;
        setConnected(false);
        retry = setTimeout(connect, 2000);
      };
    };

    connect();
    return () => {
      stopped = true;
      clearTimeout(retry);
      cancelAnimationFrame(frame);
      socket.close();
    };
  }, []);

  return { state, connected };
}
