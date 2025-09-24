from asgiref.wsgi import WsgiToAsgi
import uvicorn

from app import wsgi_app


asgi_app = WsgiToAsgi(wsgi_app)


if __name__ == '__main__':
    uvicorn.run(asgi_app)
