---
name: websocket-implementer
description: Implement real-time WebSocket connections. Use when the user needs to add live updates, chat functionality, or bi-directional communication.
---

# WebSocket Implementer

Build real-time features with WebSocket connections.

## Server Implementation (Node.js)

```javascript
import { WebSocketServer } from 'ws';

const wss = new WebSocketServer({ port: 8080 });

const clients = new Map();

wss.on('connection', (ws, req) => {
  const userId = authenticateConnection(req);
  clients.set(userId, ws);

  ws.on('message', (data) => {
    const message = JSON.parse(data);
    handleMessage(userId, message);
  });

  ws.on('close', () => {
    clients.delete(userId);
  });

  // Send welcome message
  ws.send(JSON.stringify({ type: 'connected', userId }));
});

function broadcast(data) {
  const message = JSON.stringify(data);
  for (const client of clients.values()) {
    if (client.readyState === WebSocket.OPEN) {
      client.send(message);
    }
  }
}

function sendToUser(userId, data) {
  const client = clients.get(userId);
  if (client?.readyState === WebSocket.OPEN) {
    client.send(JSON.stringify(data));
  }
}
```

## Socket.io (with rooms)

```javascript
import { Server } from 'socket.io';

const io = new Server(3000, {
  cors: { origin: '*' }
});

io.on('connection', (socket) => {
  // Join a room
  socket.on('join-room', (roomId) => {
    socket.join(roomId);
  });

  // Send to room
  socket.on('message', (data) => {
    io.to(data.roomId).emit('message', {
      userId: socket.userId,
      text: data.text,
      timestamp: Date.now(),
    });
  });

  // Typing indicator
  socket.on('typing', (roomId) => {
    socket.to(roomId).emit('user-typing', socket.userId);
  });
});
```

## Client Implementation

```javascript
const socket = new WebSocket('wss://example.com/ws');

socket.onopen = () => {
  console.log('Connected');
  socket.send(JSON.stringify({ type: 'subscribe', channel: 'updates' }));
};

socket.onmessage = (event) => {
  const data = JSON.parse(event.data);
  handleMessage(data);
};

socket.onclose = () => {
  // Reconnect logic
  setTimeout(() => connect(), 1000);
};
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Heartbeat | Keep connections alive |
| Reconnection | Auto-reconnect with backoff |
| Authentication | Verify on connection |
| Rate limiting | Prevent spam |
| Message validation | Sanitize inputs |
