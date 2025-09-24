from flask import Flask, render_template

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


if __name__ == '__main__':
    app.run(debug=True)