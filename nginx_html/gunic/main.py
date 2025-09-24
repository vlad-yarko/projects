from flask import Flask, request


app = Flask(__name__)


@app.route("/")
def root():
    return {"message": "hello world"}


@app.route("/apple")
def apple():
    headers = request.headers
    data = [{"name:": name, "value": value} for name, value in headers.items()]
    return {"apple": "apple", "data": data}
