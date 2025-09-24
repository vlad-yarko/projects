from flask import Flask, render_template, request, redirect, url_for, session, flash, abort, make_response
import os
from datetime import timedelta
from sqlalchemy import select, insert, and_
from engine import sync_session_fabric, async_session_fabric
from models import User

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')
app.permanent_session_lifetime = timedelta(minutes=15)


@app.route('/')
def home():
    is_recent_user = request.cookies.get('user', "")
    content = render_template('recent.html', user=is_recent_user)
    res = make_response(content)
    res.set_cookie(key='user', value='yes', max_age=3600)
    return res


@app.route('/sign_up', methods=['POST', 'GET'])
def sign_up_site():
    if request.method == 'POST':
        print('Sign up post')
        user_first_name = request.form['first_name']
        user_last_name = request.form['last_name']
        user_password = request.form['password']
        with sync_session_fabric() as s:
            u = s.execute(select(User).where(User.last_name == user_last_name)).scalar()
            if not u:
                print('user is')
                flash('You signed up successfully', category='success')
                s.execute(insert(User).values(first_name=user_first_name, last_name=user_last_name, password=user_password))
                s.commit()
                return redirect(url_for('home'))
            else:
                print('there is not user')
                flash('You have already account', category='error')
                return redirect(url_for('sign_up_site'))
    else:
        print('Sign up get')
        return render_template('sign_up.html')


@app.route('/account', methods=['GET', 'POST'])
def login_site():
    if request.method == 'POST':
        user_last_name = request.form['last_name']
        user_password = request.form['password']
        with sync_session_fabric() as s:
            u = s.execute(select(User).where(User.last_name == user_last_name)).scalar()
            if u:
                if user_password == u.password:
                    session.permanent = True
                    flash('You logged in successfully', category='success')
                    session['usr'] = request.form['first_name']
                    session.modified = True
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
def user():
    usr = session.get('usr', None)
    if usr:
        return render_template('user.html', user=usr, title='Work page')
    else:
        flash('You are not logged in', category='error')
        return redirect(url_for('login_site'))


@app.route('/logout')
def logout_site():
    usr = session.get('usr', None)
    if usr is not None:
        session['usr'] = None
        session.modified = True
        flash('You logged out successfully', category='success')
        return redirect(url_for('login_site'))
    else:
        flash('You are not logged in', category='error')
        return redirect(url_for('login_site'))


@app.errorhandler(404)
def error_404(error):
    return render_template('page404.html', title='nothing')


@app.route('/abort')
def abort_error():
    return abort(404)


@app.before_request
def before_request():
    print('before request')


@app.after_request
def after_request(response):
    print('after request')
    return response


@app.teardown_request
def teardown_request(response):
    print('teardown request')
    return response


if __name__ == '__main__':
    app.run(debug=True, port=8000)
