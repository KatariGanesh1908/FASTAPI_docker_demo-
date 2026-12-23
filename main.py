
from fastapi import FastAPI

app = FastAPI(title="FastAPI Docker Demo")

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Docker Demo"}

@app.get("/hello")
def hello():
    return {"message": "Hello! Docker is coming."}

@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}
