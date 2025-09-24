from typing import List
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []  # Зберігає активні з'єднання

    async def connect(self, websocket: WebSocket):
        await websocket.accept()  # Приймає з'єднання
        self.active_connections.append(websocket)  # Додає нове з'єднання до списку

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)  # Безпечне видалення

    async def send_personal_message(self, message: str, websocket: WebSocket):
        try:
            await websocket.send_text(message)  # Надсилає персональне повідомлення
        except Exception:
            self.disconnect(websocket)  # Якщо помилка — видаляємо з'єднання

    async def broadcast(self, message: str):
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_text(message)  # Надсилає повідомлення кожному
            except Exception:
                disconnected.append(connection)  # Збираємо розірвані з'єднання
        for conn in disconnected:
            self.disconnect(conn)  # Прибираємо непрацюючі з'єднання

manager = ConnectionManager()  # Створюємо екземпляр менеджера
