
import enum
import json
import os


class State(enum.StrEnum):
    Pending = 'Pending'
    Active = 'Active'
    Done = 'Done'
    Archived = 'Archived'


class Task:
    id: str
    name: str
    state: State

    def __init__(self, id: str, name: str, state: State):
        self.id = id
        self.name = name
        self.state = state

    def is_pending(self) -> bool:
        return self.state == State.Pending

    def is_active(self) -> bool:
        return self.state == State.Active


class TaskService:

    @staticmethod
    def get_all() -> list[Task]:
        relative_path = './tasks.json'

        if not os.path.isfile(relative_path):
            with open(relative_path, 'w') as f:
                f.write(json.dumps([]))

        tasks: list[Task] = []
        with open(relative_path, 'r') as f:
            raw = json.load(f)
            for entry in raw:
                task = Task(entry["id"], entry["name"], entry["state"])
                tasks.append(task)
        return tasks
