from flask import Flask, render_template
from asgiref.wsgi import WsgiToAsgi
import uvicorn


app = Flask(__name__)


@app.get('/')
async def home_hand():
    return render_template(
        'index.html',
        products=[
            'tomato',
            'potato',
            'anal plug'
        ]
    )


asgi_app = WsgiToAsgi(app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)
