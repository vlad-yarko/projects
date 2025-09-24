from flask import Flask
from flasgger import Swagger
from flask_cors import CORS
from flask_wtf.csrf import CSRFProtect
from asgiref.wsgi import WsgiToAsgi
import uvicorn

from src.routers import txt, csrf
from src.config import settings


wsgi_app = Flask(__name__)
wsgi_app.register_blueprint(txt.router, url_prefix='/txt')
wsgi_app.register_blueprint(csrf.router, url_prefix='/csrf')
swagger = Swagger(app=wsgi_app)
csrf_protection = CSRFProtect(wsgi_app)
CORS(wsgi_app)
wsgi_app.secret_key = settings.SECRET_KEY


asgi_app = WsgiToAsgi(wsgi_app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)
