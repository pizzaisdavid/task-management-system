
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.events import Key
from textual.message import Message
from textual.widgets import ListView, ListItem, Static


import json
import os


class Task:
    id: str
    name: str

    def __init__(self, id: str, name: str):
        self.id = id
        self.name = name


class ActiveTasksService:

    @staticmethod
    def get_all() -> list[Task]:
        filepath = './tasks_active.json'

        if not os.path.isfile(filepath):
            with open(filepath, 'w') as f:
                f.write(json.dumps([]))

        tasks: list[Task] = []
        with open(filepath, 'r') as f:
            raw = json.load(f)
            for entry in raw:
                task = Task(entry["id"], entry["name"])
                tasks.append(task)
        return tasks


class ActiveTasksComponent(Vertical, can_focus=True):

    content: ListView

    class OutboundRight(Message):
        pass

    class OutboundLeft(Message):
        pass

    def __init__(self, entries: list[Task]):
        super().__init__()
        self.content = ListView(*[ListItem(Static(e.name)) for e in entries])

    def compose(self) -> ComposeResult:
        yield Static('tasks')
        yield Static('active')
        yield self.content

    def on_key(self, event: Key) -> None:
        print(event.key)
        if event.key == 'right':
            self.post_message(self.OutboundRight())
            event.stop()
        if event.key == 'left':
            self.post_message(self.OutboundLeft())
            event.stop()

    def on_focus(self) -> None:
        self.content.focus()
