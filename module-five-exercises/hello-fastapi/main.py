from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Hello FastAPI!"}

@app.get("/hello")
def hello():
    return "Hello, FastAPI!"

@app.get("/info")
def info():
    return {
        "name": "Hello FastAPI",
        "version": "1.0",
        "description": "My first FastAPI project"
    }
@app.get("/items")
def get_items():
    return [
        {"id": 1, "name": "Laptop"},
        {"id": 2, "name": "Mouse"},
        {"id": 3, "name": "Keyboard"}
    ]
@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {
        "id": item_id,
        "name": f"Item {item_id}"
    }