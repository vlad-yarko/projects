from flask import Flask, g, session
# from flasgger import Swagger
from flask_cors import CORS
from app.src.routers import txt, csrf
from flask_restx import Api


wsgi_app = Flask(__name__)
# swagger = Swagger(app=wsgi_app)
CORS(wsgi_app, supports_credentials=True)
api = Api(
    app=wsgi_app,
    title='My swagger',
    description='JOJO',
    doc='/swagger'
)
api.add_namespace(txt.ns, path='/txt')
# api.add_namespace(csrf.ns, path='/csrf')

