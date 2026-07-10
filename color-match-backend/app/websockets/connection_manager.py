from fastapi import WebSocket
from typing import Dict, List

class ConnectionManager:
    def __init__(self):
        # Maping of ID of room active into the sockets list
        # EXample: {"room-123": [ws1, ws2, ws3]}
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, room_id: str):
        """Acept and register a room"""
        await websocket.accept()
        if room_id not in self.active_connections:
            self.active_connections[room_id] = []
        self.active_connections[room_id].append(websocket)

    def disconnect(self, websocket: WebSocket, room_id: str):
        """Use case of delete room"""
        if room_id in self.active_connections:
            if websocket in self.active_connections[room_id]:
                self.active_connections[room_id].remove(websocket)
            # Limpieza: si la sala se queda vacía, la borramos de la memoria
            if len(self.active_connections[room_id]) == 0:
                del self.active_connections[room_id]

    async def send_personal_message(self, message: dict, websocket: WebSocket):
        """Send a  JSON to a player (example. Error)."""
        await websocket.send_json(message)

    async def broadcast_to_room(self, message: dict, room_id: str, skip: WebSocket = None):
        """Send a GLOBAL JSON to a players"""
        if room_id in self.active_connections:
            for connection in self.active_connections[room_id]:
                if connection is not skip:
                    await connection.send_json(message)

#Global instance to manage instance
manager = ConnectionManager()