from fastapi import FastAPI
import uvicorn


app = FastAPI(debug=True)


uvicorn.run(app, port=9000)
