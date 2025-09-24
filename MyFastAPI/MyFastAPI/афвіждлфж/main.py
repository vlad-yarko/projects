from random import randint
import asyncio
from flask import Flask, render_template, abort, request, redirect, url_for
from asgiref.wsgi import WsgiToAsgi
import uvicorn
from aiosqlite import connect


async def create_db():
    async with connect('database.db') as conn:
        await conn.execute("""
CREATE TABLE IF NOT EXISTS register (
    id serial PRIMARY KEY,
    name TEXT NOT NULL,
    desired_time TEXT NOT NULL
)        
""")
        await conn.commit()


async def insert_register(name, desired_time):
    async with connect('database.db') as conn:
        await conn.execute(f"""
INSERT INTO register ('name', 'desired_time') VALUES
('{name}', '{desired_time}');
""")
        await conn.commit()


async def select_register():
    async with connect('database.db') as conn:
        async with conn.execute("SELECT * FROM register") as cursor:
            return await cursor.fetchall()


app = Flask(__name__)


places = [
    {'name': 'a'},
    {'name': 'b'},
    {'name': 'c'},
    {'name': 'd'},
    {'name': 'e'}
]

movies = [
    {'id': 1,'name': 'a', 'description': 'a'},
    {'id': 2,'name': 'b', 'description': 'b'},
    {'id': 3,'name': 'c', 'description': 'c'},
    {'id': 4,'name': 'd', 'description': 'd'}
]


@app.route('/')
async def home_page():
    response = render_template(
        'index.html',
        title='Home'
    )
    return response


@app.route('/countries')
async def countries_hand():
    response = render_template(
        'countries.html',
        title='countries',
        places=places
    )
    return response


@app.route('/contact')
async def contact_hand():
    response = render_template(
        'contact.html',
        title='contact'
    )
    return response


@app.route('/movies')
async def movies_hand():
    response = render_template(
        'movies.html',
        title='movies',
        movies=movies
    )
    return response


@app.route('/movie/<int:id>')
async def movie_hand(id):
    try:
        response = render_template(
            'movie.html',
            title='movie',
            movie=movies[id - 1]
        )
        return response
    except IndexError:
        abort(404)


@app.route('/random')
async def random_movie_hand():
    movie = movies[randint(0, 3)]
    response = render_template(
        'movie.html',
        title='random movie',
        movie=movie
    )
    return response


@app.route('/event_register', methods=['POST', 'GET'])
async def event_register_hand():
    # await create_db()
    if request.method == 'GET':
        return render_template(
            'event_register.html',
            title='event register'
        )
    form = request.form
    await insert_register(form['name'], form['date'])
    return redirect(url_for('home_page', title='home'))


@app.route('/participants')
async def participants_hand():
    # await create_db()
    participants = await select_register()
    response = render_template(
        'participants.html',
        title='participants',
        participants=participants
    )
    return response


asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    # asyncio.run(create_db())
    uvicorn.run(asgi_app)
