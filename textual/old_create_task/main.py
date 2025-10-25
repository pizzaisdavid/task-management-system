
from textual import on
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Container
from textual.screen import Screen
from textual.widgets import Footer, Label, Input

from typing import TypedDict
import uuid


class Task(TypedDict):
    id: str
    name: str


class Main(Screen[Task | None]):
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
        self.dismiss(None)

    @on(Input.Submitted)
    def action_submit(self, event: Input.Submitted) -> None:
        self.dismiss(
            {
                "name": event.value,
                "id": str(uuid.uuid4())
            }
        )
