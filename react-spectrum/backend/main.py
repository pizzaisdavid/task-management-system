################################################################################
#
# Setup:
#   1) Create a virtual environment.
#        python -m venv .venv
#
#   2) Activate the virtual environment.
#        On Windows in PowerShell:
#          .\.venv\Scripts\activate
#        On Linux:
#          source ./.venv/bin/activate
#
#   3) Install dependencies:
#        pip install -r requirements.txt
#
#
# Running:
#   uvicorn main:app --host 0.0.0.0 --port 9122
#
#
# For adding a dependency:
#   pip install x
#   pip freeze > requirements.txt
#
################################################################################


from fastapi import FastAPI
from pydantic import BaseModel, StrictStr, StrictInt
from tinydb import TinyDB, Query


app = FastAPI()
database = TinyDB('./data/database.json')


class TaskModel(BaseModel):
    id: StrictStr
    mame: StrictStr
    priority: StrictInt


TaskQuery = Query()

tasks_table = database.table('tasks')


@app.get('/')
def read_root():
    return {'status': 'success'}


@app.get('/tasks', response_model=list[TaskModel])
def list_tasks():
    return tasks_table.all()


@app.post('/task')
def create_task(new_task: TaskModel):
    tasks_table.insert(new_task.model_dump())
    return {'status': 'success'}


@app.put('/task')
def update_task(task: TaskModel):
    tasks_table.update(task.model_dump(), TaskQuery.id == task.id)
    return {'status': 'success'}
