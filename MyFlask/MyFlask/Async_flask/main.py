from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
import os
from datetime import timedelta
from sqlalchemy import select, insert, and_
from engine import sync_session_fabric, async_session_fabric
from models import User
from asgiref.wsgi import WsgiToAsgi

app = Flask(__name__)
app.secret_key = "lfaj;dlfja;fjaklkdfaj;da"
app.permanent_session_lifetime = timedelta(minutes=15)


@app.route('/')
async def home():
    return render_template('index.html')


@app.route('/sign_up', methods=['POST', 'GET'])
async def sign_up_site():
    if request.method == 'POST':
        user_first_name = request.form['first_name']
        user_last_name = request.form['last_name']
        user_password = request.form['password']
        async with async_session_fabric() as s:
            data = await s.execute(select(User).where(User.last_name == user_last_name))
            u = data.scalar()
            if not u:
                flash('You signed up successfully', category='success')
                await s.execute(insert(User).values(first_name=user_first_name, last_name=user_last_name, password=user_password))
                await s.commit()
                return redirect(url_for('home'))
            else:
                flash('You have already account', category='error')
                return redirect(url_for('sign_up_site'))
    else:
        return render_template('sign_up.html')


@app.route('/account', methods=['GET', 'POST'])
async def login_site():
    if request.method == 'POST':
        user_last_name = request.form['last_name']
        user_password = request.form['password']
        async with async_session_fabric() as s:
            data = await s.execute(select(User).where(User.last_name == user_last_name))
            u = data.scalar()
            if u:
                if user_password == u.password:
                    session.permanent = True
                    flash('You logged in successfully', category='success')
                    session['usr'] = request.form['first_name']
                    return redirect(url_for('user'))
                else:
                    flash('Incorrect password or last name', category='error')
                    return redirect(url_for('login_site'))
            else:
                flash('Incorrect password or last name', category='error')
                return redirect(url_for('login_site'))
    else:
        usr = session.get('usr', None)
        if usr is not None:
            flash('You have already logging in', category='error')
            return redirect(url_for('user'))
        else:
            return render_template('account.html', title='Login page')


@app.route('/user')
async def user():
    usr = session.get('usr', None)
    if usr:
        return render_template('user.html', user=usr, title='Work page')
    else:
        flash('You are not logged in', category='error')
        return redirect(url_for('login_site'))


@app.route('/logout')
async def logout_site():
    usr = session.get('usr', None)
    if usr is not None:
        session['usr'] = None
        flash('You logged out successfully', category='success')
        return redirect(url_for('login_site'))
    else:
        flash('You are not logged in', category='error')
        return redirect(url_for('login_site'))


@app.errorhandler(404)
async def error_404(error):
    return render_template('page404.html', title='nothing')


@app.route('/abort')
async def abort_error():
    return abort(404)


# if __name__ == '__main__':
#     app.run(debug=True, port=5000)


asgi_app = WsgiToAsgi(app)