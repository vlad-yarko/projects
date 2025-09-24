# from flask import Flask, render_template, abort
# from asgiref.wsgi import WsgiToAsgi
import uvicorn
from aiohttp import ClientSession
import asyncio
#
#
# app = Flask(__name__)
#
#
# @app.get()
#
#
# asgi_app = WsgiToAsgi(app)
#
#
# if __name__ == '__main__':
#     uvicorn.run(asgi_app)


async def get_all():
    async with ClientSession() as session:
        async with session.get('https://jsonplaceholder.typicode.com/posts') as response:
            j = []
            count = 0
            for i in await response.json():
                if count == 4:
                    break
                count += 1
                j.append((i['id'], i['title']))
            return j


print(asyncio.run(get_all()))
