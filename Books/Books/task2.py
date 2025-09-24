from flask import Flask, abort

from uvicorn import run

from asgiref.wsgi import WsgiToAsgi


app = Flask(__name__)


my_sql = {
    1: 'book1',
    2: 'book2',
    3: 'book3'
}


@app.route('/')
async def home_hand():
    return 'Головна сторінка з привітанням'


@app.route('/books')
async def books_hand():
    books = ' '.join((my_sql[book] for book in my_sql))
    return books


@app.route('/book/<int:id>')
async def one_book_hand(id):
    if id in my_sql:
        return my_sql[id]
    else:
        abort(404)


@app.errorhandler(404)
async def error404(error):
    return 'loh cvetochniy'


asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    run(asgi_app)
