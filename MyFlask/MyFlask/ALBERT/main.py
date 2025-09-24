from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def start():
    return render_template('index.html', title='My dog')


@app.route('/childhoodphotos')
def childhood_handler():
    return render_template('childhoodphotos.html', title='Current photos')


@app.route('/current_photos')
def current_handler():
    return render_template('current_photos.html', title='Child photos')


if __name__ == '__main__':
    app.run(port=8000, debug=True)