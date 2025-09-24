# Я побуду замість тебе і сам зроблю на фреймворці)

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from uvicorn import run


app = FastAPI()


@app.get('/', response_class=HTMLResponse)
async def about_me_hand():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width-device-width">
    <title>About me</title>
</head>
<body>
    <h1>Про мене</h1>
</body>
</html>
"""


if __name__ == '__main__':
    run(app, port=7000)
