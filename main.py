from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

name="tej"
name2="arjun"

data={"1": "tej",
 "2": "arjun"}

todos = [
    {"id": 1, "task": "tej"},
    {"id": 2, "task": "arjun"}
]

id_counter = 3

@app.get("/todos")
def read_todos():
    return todos

@app.get("/login/")
def read_root():
    return data


@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/todos")
def add_todo(todo: dict):
    global id_counter

    new_todo = {
        "id": id_counter,
        "task": todo["task"]
    }

    todos.append(new_todo)
    id_counter += 1

    return new_todo