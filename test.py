from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def add(x:int, y:int):
    return x + y

@app.post("/")
def subtract(x: int, y: int):
    return x - y

print(add(1, 2))  # This line is not necessary for the FastAPI app to work

class subractModel(BaseModel):
    x: int
    y: int

@app.post("/subtract")
def subtract_model(model: subractModel):
    return subtract(model.x, model.y)
    return m   