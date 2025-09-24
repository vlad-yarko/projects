from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse, HTMLResponse


a = FastAPI()


@a.get('/', response_class=JSONResponse)
async def home_json():
    return JSONResponse(
        status_code=200,
        content={
            'message': 'Hello my parser',
            'Are you stupid': 'Yes'
        }
    )


@a.get('/html', response_class=HTMLResponse)
async def html_hand(mode = Query(default=None)):
    if mode:
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style>
    body {
        background-color: black
    }
    </style>
</head>
<body>
    <h1>HEEELL YEAH</h1>
</body>
</html>    
"""
    return"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    <h1>HEEELL YEAH</h1>
</body>
</html>    
"""