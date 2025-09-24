from flask import Flask, render_template, send_file

app = Flask(__name__)


@app.route('/index')
@app.route('/')
def index():
    return "index"


@app.route('/about')
def about():
    return "<h1>My name is DRAGO</h1>"


@app.route('/command')
def command():
    return render_template("index.html", BO="YEEEP", PO='MY name')


@app.route('/list')
def lst():
    return render_template('index.html', Title='List', items=['a', 'b', 'c', 'd'])


@app.route('/w')
def my_w():
    return send_file('templates/my.html')


@app.route('/home/<username>/<path:last_name>')
def home_page(username, last_name):
    return render_template('home_page.html', username=username, last_name=last_name)


if __name__ == '__main__':
    app.run(debug=True)