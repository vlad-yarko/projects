from flask import Flask
from flasgger import Swagger
from asgiref.wsgi import WsgiToAsgi
import uvicorn

from src.routers import home, account, product


app = Flask(__name__)
app.register_blueprint(home.router, url_prefix='/')
app.register_blueprint(account.router, url_prefix='/accounts')
app.register_blueprint(product.router, url_prefix='/images')

swagger = Swagger(app)

asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)
