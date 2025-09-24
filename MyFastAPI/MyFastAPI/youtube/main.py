from flask import Flask, render_template, abort
from asgiref.wsgi import WsgiToAsgi
from uvicorn import run


app = Flask(__name__)


channels = [
    {"id": 1, "name": "MrBeast", "subscribers": "200M+", "description": "Insane challenges & crazy giveaways!", "url": "https://www.youtube.com/c/MrBeast6000"},
    {"id": 2, "name": "Marques Brownlee", "subscribers": "17M+", "description": "High-quality tech reviews and insights.", "url": "https://www.youtube.com/c/mkbhd"},
    {"id": 3, "name": "Veritasium", "subscribers": "13M+", "description": "Science and engineering explained.", "url": "https://www.youtube.com/c/veritasium"},
    {"id": 4, "name": "Kurzgesagt", "subscribers": "21M+", "description": "Explaining the universe in a fun way.", "url": "https://www.youtube.com/c/Kurzgesagt"},
    {"id": 5, "name": "TEDx Talks", "subscribers": "38M+", "description": "Inspiring talks from around the world.", "url": "https://www.youtube.com/c/TEDxTalks"}
]


@app.get('/')
async def home_page():
    response = render_template(
        'index.html',
        channels=channels
    )
    return response


@app.get('/channel/<int:id>')
async def channel_hand(id: int):
    try:
        channel = channels[id - 1]
    except IndexError:
        abort(404)
    response = render_template(
        'channel.html',
        channel=channel
    )
    return response


asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    run(asgi_app)
