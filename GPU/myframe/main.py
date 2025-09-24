import time
from pydantic import BaseModel, ConfigDict
from fastapi import FastAPI, HTTPException, APIRouter, Request, Response
from fastapi.responses import JSONResponse
import uvicorn
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint


class ProcessTime(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        start_time = time.time()
        request.state.message = 'Hello from middleware'
        response = await call_next(request)
        end_time = str(time.time() - start_time)
        response.headers['TIME'] = end_time
        return response


class RequestedBody(BaseModel):
    username: str
    password: str

    model_config = ConfigDict(from_attributes=True)


# @app.get('/middleware')
# async def middleware_hand(request: Request):
#     return JSONResponse(
#         status_code=200,
#         content={
#             'message': request.state.message
#         }
#     )
#
#
# @app.get('/item/{id}', summary='JOJO', tags=['JOJO'])
# async def item(id: int):
#     return {'id': id}
#
#
# @app.get('/error')
# async def error():
#     raise HTTPException(status_code=422, )
#
#
# @app.post('/body', tags=['BODY'], summary='requested body', response_model=RequestedBody)
# async def body_hand(body: RequestedBody):
#     return body
#
#
# @app.get('/description', deprecated=True, dependencies=[])
# async def description_handler():
#     """
#     Description
#
#     # HUI
#     - **name**: holy shit
#     """
#     return {'nothing': 'nothing'}


tags_metadata = [
    dict(
        name='TERMS',
        description='Terms of **service**',
        externalDocs=dict(
            descrition='External docs of **terms**',
            url='http://localhost:8000/docs#/',
        )
    ),
    dict(
        name='WEB',
        description='Web site'
    )
]


app = FastAPI(
    title='REST API',
    description='# a;lsfjkd;lkdsj',
    version='0.0.1',
    terms_of_service='http://127.0.0.1:8000/terms_of_service',
    contact=dict(
        name='REST API',
        url='http://127.0.0.1:8000/web-site',
        email='vladyarik88888@gmail.com'
    ),
    license_info=dict(
        name='Licence Apache 2.0',
        url='https://www.apache.org/licenses/LICENSE-2.0'
    ),
    openapi_tags=tags_metadata,
    openapi_url='/api/v1/openapi.json',
    docs_url='/swagger',
    redoc_url=None
)

app.add_middleware(ProcessTime)


@app.get('/terms_of_service', tags=['TERMS'])
async def terms_of_service_handler():
    return {'message', 'Terms of service'}


@app.get('/web-site', tags=['WEB'])
async def web_site_handler():
    return {'message', 'web site'}


if __name__ == '__main__':
    uvicorn.run('myframe.main:app', reload=True)
