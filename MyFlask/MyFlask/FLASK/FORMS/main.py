from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/account', methods=['GET', 'POST'])
def login_site():
    if request.method == 'POST':
        print(request.form['last_name'])
        return render_template('good_login.html')
    else:
        print(request.form)
        return render_template('account.html')


if __name__ == '__main__':
    app.run(debug=True, port=8000)