from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def initial():
    return {"message": "Hello World!"}


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Service is healthy"}