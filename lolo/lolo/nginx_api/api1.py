from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.get('/')
async def home_page():
    return {'message': 'API1'}


if __name__ == '__main__':
    uvicorn.run("api1:app", reload=True, port=8000)


    # HTTPS server
    #
    #server {
    #    listen       443 ssl;
    #    server_name  localhost;

    #    ssl_certificate      cert.pem;
    #    ssl_certificate_key  cert.key;

    #    ssl_session_cache    shared:SSL:1m;
    #    ssl_session_timeout  5m;

    #    ssl_ciphers  HIGH:!aNULL:!MD5;
    #    ssl_prefer_server_ciphers  on;

    #    location / {
    #        root   html;
    #        index  index.html index.htm;
    #    }
    #}
