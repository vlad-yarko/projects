from flask import Flask
from flask_cors import CORS
# from flask_caching import Cache
# from flask_restx import Api
from flasgger import Swagger
from asgiref.wsgi import WsgiToAsgi

from .routers import auth, protected


wsgi_app = Flask(__name__)

wsgi_app.register_blueprint(auth.router)
wsgi_app.register_blueprint(protected.router)

wsgi_app.config['SWAGGER'] = {
    'title': 'AUTH api',
    'specs_route': '/swagger'
}
Swagger(wsgi_app)

CORS(wsgi_app, supports_credentials=True, origins=['http://localhost:5173'])

# wsgi_app.config['CACHE_TYPE'] = 'simple'
# wsgi_app.config['CACHE_DEFAULT_TIMEOUT'] = 30
# wsgi_app.config['CACHE_KEY_PREFIX'] = 'myapp_'
#
# cache = Cache()
# cache.init_app(wsgi_app)


# @wsgi_app.route('/')
# @cache.cached(timeout=60)
# async def get_data():
#     return 'Vasa'


# api = Api(
#     app=wsgi_app,
#     title='Auth swagger',
#     description='Auth swagger',
#     doc='/swagger'
# )
# api.add_namespace(auth.router, path='/auth')
# api.add_namespace(protected.router, path='/protected')

asgi_app = WsgiToAsgi(wsgi_app)
