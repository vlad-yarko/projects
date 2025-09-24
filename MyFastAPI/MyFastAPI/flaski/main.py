from flask import Flask
from asgiref.wsgi import WsgiToAsgi
from uvicorn import run
from flaski.routers import base


a = Flask(__name__)
a.register_blueprint(base.router)


app = WsgiToAsgi(a)


run(app)
