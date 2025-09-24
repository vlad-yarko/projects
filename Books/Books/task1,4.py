from flask import Flask, jsonify

from asgiref.wsgi import WsgiToAsgi

import uvicorn


app = Flask(__name__)


@app.route('/about')
async def about_hand():
    return "Про нас"


@app.route('/')
async def main_page_hand():
    return "Головна сторінка"


@app.route('/user/<username>/')
async def hello_username_hand(username):
    return f"Hello {username}"


@app.route('/contact')
async def contact_page_hand():
    return 'Сторінка контактів'


@app.route('/multiply/<int:num1>/<int:num2>')
async def multiply_hand(num1, num2):
    return str(num1 * num2)


@app.route('/json-example')
async def json_hand():
    # Буде не ок бо не поставлена кодирока
    data = {
        'message': 'Урок Flask завершено успішно'
    }
    response = jsonify(
        data
    )
    return response


asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)
