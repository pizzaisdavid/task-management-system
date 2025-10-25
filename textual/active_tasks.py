
from textual import on
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Container, Vertical
from textual.events import Key
from textual.screen import Screen
from textual.message import Message
from textual.widgets import ListView, ListItem, Static, Footer, Label, Input

from tinydb import TinyDB, Query

import uuid


class Task:
    id: str
    name: str
    priority: int

    def __init__(self, id: str, name: str, priority: int):
        self.id = id
        self.name = name
        self.priority = priority


class TaskCreationScreen(Screen[bool | None]):
    CSS = """
    Screen {
        align: center middle;
    }
    #form {
        width: auto;
        height: auto;
    }
    #input_task_name {
        width: 35;
        margin: 1 1 1 1;
    }
    """
    BINDINGS = [
        Binding(key="escape", action="cancel", description="Cancel"),
        Binding(key="enter", action="submit", description="Submit")
    ]

    def compose(self) -> ComposeResult:
        yield Container(
            Label("Enter a task name:"),
            Input(placeholder="Example", id="input_task_name"),
            Label("(shorter is better)"), id="form")
        yield Footer()

    def action_cancel(self) -> None:
        self.dismiss(False)

    @on(Input.Submitted)
    def action_submit(self, event: Input.Submitted) -> None:
        id = str(uuid.uuid4())
        name = event.value
        priority = 0
        task = Task(id, name, priority)
        ActiveTasksService.create(task)
        self.dismiss(True)


class ActiveTasksService:

    @staticmethod
    def get_all() -> list[Task]:
        db = TinyDB('./data.json')
        table = db.table('tasks')
        tasks: list[Task] = []
        for document in table.all():
            id = document['id']
            name = document['name']
            priority = document['priority']

            task = Task(id, name, priority)
            tasks.append(task)

        tasks.sort(key=lambda t: t.priority, reverse=True)
        return tasks

    @staticmethod
    def create(task: Task) -> None:
        db = TinyDB('./data.json')
        table = db.table('tasks')
        table.insert({
            "name": task.name,
            "priority": task.priority,
            "id": task.id
        })

    @staticmethod
    def update(task: Task) -> None:
        db = TinyDB('./data.json')
        table = db.table('tasks')
        table.update({
            "name": task.name,
            "priority": task.priority,
            "id": task.id
        }, Query().id == task.id)


class ActiveTaskComponent(ListItem, can_focus=True):

    ui_name: Static
    ui_priority: Static

    def __init__(self, task: Task):
        super().__init__()
        self.ui_name = Static(task.name)
        self.ui_priority = Static(str(task.priority))

    def compose(self) -> ComposeResult:
        yield self.ui_name
        yield self.ui_priority


class ActiveTasksComponent(Vertical, can_focus=True):

    BINDINGS = [
        Binding(
            key="1/0",
            action="placeholder",
            description="modify priority",
            priority=False
        ),
        Binding(
            key="1",
            action="increase_priority",
            description="increase priority",
            show=False
        ),
        Binding(
            key="0",
            action="decrease_priority",
            description="decrease priority",
            show=False
        )
    ]

    entries: list[Task]
    content: ListView

    class OutboundRight(Message):
        pass

    class OutboundLeft(Message):
        pass

    def __init__(self, entries: list[Task]):
        super().__init__()
        self.entries = entries
        self.content = ListView(
            *[ActiveTaskComponent(e) for e in entries])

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

    def action_increase_priority(self) -> None:
        print('action_increase_priority')
        index = self.content.index
        if index is None:
            return
        entry = self.entries[index]
        entry.priority += 1
        ActiveTasksService.update(entry)
        self.app.refresh(recompose=True)

    def action_decrease_priority(self) -> None:
        print('decrease_priority')

    def on_focus(self) -> None:
        self.content.focus()
