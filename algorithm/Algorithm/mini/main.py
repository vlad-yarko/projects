import os

from flask import Flask, render_template, request, redirect, url_for
from flask_login import login_required, current_user, login_user, logout_user, LoginManager

from dotenv import load_dotenv

from mini.db import Session, Users

load_dotenv()

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024
app.config["MAX_FORM_MEMORY_SIZE"] = 1024 * 1024
app.config["MAX_FORM_PARTS"] = 500

app.config["SECRET_KEY"] = '97-g279-G_'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    with Session() as session:
        user = session.query(Users).filter_by(id=user_id).first()
        if user:
            return user


@app.route("/")
@app.route("/home")
@login_required
def index():
    return render_template("index.html", username=current_user.nickname)


@app.route('/login', method=['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        nickname = request.form['nickname']
        password = request.form['password']

        with Session() as session:
            user = session.query(Users).filter_by(nickname=nickname).first()

            if user and user.check_password(password):
                login_user(user)
                return redirect(url_for('home'))

    return render_template('login.html')


if __name__ == "__main__":
    app.run(debug=True)
