from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
import secrets


app = FastAPI()


# Простий приклад генерації і зберігання CSRF токена у сесії (треба допрацювати під реальні сесії)
csrf_tokens = {}


@app.get("/form", response_class=HTMLResponse)
async def get_form(session_id: str):
    token = secrets.token_urlsafe(32)
    csrf_tokens[session_id] = token
    return f"""
    <form action="/transfer" method="POST">
        <input type="hidden" name="csrf_token" value="{token}">
        <input name="to" value="">
        <input name="amount" value="">
        <button type="submit">Відправити</button>
    </form>
    """


@app.post("/transfer")
async def transfer(to: str = Form(...), amount: int = Form(...), csrf_token: str = Form(...), session_id: str = Form(...)):
    # Перевірка CSRF токена
    if session_id not in csrf_tokens or csrf_tokens[session_id] != csrf_token:
        raise HTTPException(status_code=403, detail="CSRF token invalid")
    # Виконати логіку переказу
    return {"status": "Успішно", "to": to, "amount": amount}
