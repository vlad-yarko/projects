import logging

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse

app = FastAPI()
logging.basicConfig(level=logging.INFO)

html = """
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <title>FastAPI WebSocket Чат</title>
</head>
<body>
    <h1>Простий WebSocket Чат</h1>
    <h2 id="ws-id-display">Ваш ID: <span id="ws-id"></span></h2>

    <form onsubmit="sendMessage(event)">
        <input type="text" id="messageText" autocomplete="off" placeholder="Введіть повідомлення" required />
        <button type="submit">Надіслати</button>
    </form>

    <ul id="messages"></ul>

    <script>
        // Унікальний ID клієнта
        const client_id = Date.now();
        document.getElementById("ws-id").textContent = client_id;

        // Створення WebSocket-з'єднання
        const ws = new WebSocket(`ws://${location.hostname}:8001/ws/${client_id}`);

        // Обробка вхідних повідомлень
        ws.onmessage = function(event) {
            const messages = document.getElementById('messages');
            const message = document.createElement('li');
            message.textContent = event.data;
            messages.appendChild(message);
        };

        // Надсилання повідомлень
        function sendMessage(event) {
            event.preventDefault(); // Не перезавантажувати сторінку
            const input = document.getElementById("messageText");
            if (input.value.trim() !== "") {
                ws.send(input.value);
                input.value = '';
            }
        }

        // Додаткові події WebSocket (опційно)
        ws.onopen = () => console.log('✅ WebSocket з’єднання встановлено');
        ws.onclose = () => console.log('❌ WebSocket з’єднання закрито');
        ws.onerror = (error) => console.error('❗️ Помилка WebSocket:', error);
    </script>
</body>
</html>
"""

@app.get("/")
async def main():
    return HTMLResponse(html)

@app.websocket("/ws/{client_id}")
async def first_ws(websocket: WebSocket):
    await websocket.accept()
    logging.info("WebSocket connection was opened")

    try:
        while True:
            data = await websocket.receive_text()

            if data:
                logging.info(f"Was received data - {data}")
                await websocket.send_text(f"Tnx for message")
    except WebSocketDisconnect:
            logging.info("Клієнт від'єднався.")
    except Exception as e:
        # Обробка загальних помилок
        logging.error(f"Помилка: {e}")
    finally:
        # Закриваємо WebSocket-з'єднання
        await websocket.close()
        logging.info("WebSocket з'єднання закрито.")
