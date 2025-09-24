from flask import Flask
from asgiref.wsgi import WsgiToAsgi
from datetime import timedelta
from account.account import account
from restaurant.restaurant import restaurant


app = Flask(__name__)
app.permanent_session_lifetime = timedelta(days=7)
app.secret_key = '1234'
app.register_blueprint(account)
app.register_blueprint(restaurant)

a = WsgiToAsgi(app)