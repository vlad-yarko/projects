from flask import Flask
import uvicorn
from asgiref.wsgi import WsgiToAsgi


app = Flask(__name__)


@app.route('/')
async def home_hand():
    return "Головна сторінка з привітанням"


@app.route('/about')
async def about_hand():
    return "Про нас"


@app.route('/services')
async def services_hand():
    return "Сторінка з описом послуг"


@app.route('/contact')
async def contact_hand():
    return "Контактна сторінка з інформацією про зв'язок."


asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)
