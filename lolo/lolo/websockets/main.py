import logging

from fastapi import FastAPI, WebSocket, WebSocketDisconnect


app = FastAPI()
logging.basicConfig(level=logging.INFO)


@app.websocket("/ws")
async def my_websocket(websocket: WebSocket):
    await websocket.accept()
    logging.info("YEP")

    try:
        while True:
            data = await websocket.receive_text()
            if data:
                logging.info(f"DATA {data}")
    except WebSocketDisconnect:
        logging.info("DISCONECT")
    except Exception as e:
        logging.info(str(e))
    finally:
        await websocket.close()
        logging.info("CLOSE")
