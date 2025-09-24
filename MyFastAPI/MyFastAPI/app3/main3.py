from fastapi import FastAPI, Request, Response
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import uvicorn
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount('/static', StaticFiles(directory='app3/static'), name='static')
templates = Jinja2Templates(directory='app3/templates')


@app.get('/', response_class=HTMLResponse)
async def home_page(request: Request):
    return templates.TemplateResponse('index.html', {
        'request': request,
        'title': 'My page',
        'content': 'My content'
    })


if __name__ == '__main__':
    print('http://127.0.0.1:8000/docs') 
    uvicorn.run('app3.main3:app', reload=True)
