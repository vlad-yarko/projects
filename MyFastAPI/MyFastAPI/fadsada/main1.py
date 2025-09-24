# from aiosqlite import connect
#
#
# async def create_db():
#     asy


from sqlite3 import connect
from flask import render_template, Flask, url_for, redirect, g
from asgiref.wsgi import WsgiToAsgi
import uvicorn


# cursor = connect('my_database.db')
#
#
# cursor.execute("""
# CREATE TABLE books (
#     id int PRIMARY KEY,
#     title TEXT NOT NULL,
#     author TEXT NOT NULL,
#     year int NOT NULL
# )
# """)
#
# # cursor.execute("""
# # DROP TABLE books
# # """)
#
# cursor.commit()
#
# cursor.close()


app = Flask(__name__)


@app.route('/')
async def home_hand():
    response = render_template(
        'index.html'
    )
    return response


@app.before_request
async def before_request_hand():
    if 'db' not in g:
        g.db = connect('my_database.db')
        g.db.execute("""
CREATE TABLE IF NOT EXISTS books (
    id int PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year int NOT NULL
)
""")
        print('connect')


@app.teardown_request
async def teardown_request(response):
    g.pop('db', None)
    print('disconect')
    return response











asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)