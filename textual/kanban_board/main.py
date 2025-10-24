
import json

from textual import events
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Footer

from kanban_board.lane import Lane, Item
from create_task import CreateTaskScreen, Task


class Main(Screen):

    BINDINGS = [
        Binding(
            key="t",
            action="open_create_task_screen",
            description="Create task"
        ),
    ]

    def action_open_create_task_screen(self) -> None:
        def callback(task: Task | None) -> None:
            if task is None:
                return
            print("BOOOOOOONNNNNNNNNNNNNNNNNNNKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK")
            print(task["name"])
            print(task["id"])
        self.app.push_screen(CreateTaskScreen(), callback)

    lane_ids: list[str] = [
        "tasks_backlog",
        "tasks_selected",
        "steps_actionable",
        "steps_blocked_needs_lucia",
        "steps_blocked_waiting_for_external"
    ]

    ui_tasks_backlog: Lane
    ui_tasks_selected: Lane
    ui_steps_actionable: Lane
    ui_steps_blocked_needs_lucia: Lane
    ui_steps_blocked_waiting_for_external: Lane

    def compose(self) -> ComposeResult:
        self.ui_tasks_backlog = Lane(
            id="tasks_backlog", category="tasks", title="backlog")
        self.ui_tasks_selected = Lane(
            id="tasks_selected", category="tasks", title="selected")
        self.ui_steps_actionable = Lane(
            id="steps_actionable", category="steps", title="actionable")
        self.ui_steps_blocked_needs_lucia = Lane(
            id="steps_blocked_needs_lucia", category="steps", title="needs Lucia")
        self.ui_steps_blocked_waiting_for_external = Lane(
            id="steps_blocked_waiting_for_external", category="steps", title="waiting for external")

        with Horizontal():
            yield self.ui_tasks_backlog
            yield self.ui_tasks_selected
            yield self.ui_steps_actionable
            yield self.ui_steps_blocked_needs_lucia
            yield self.ui_steps_blocked_waiting_for_external
        yield Footer()

    def on_mount(self) -> None:
        tasks_backlog: list[Item] = []
        try:
            with open("./tasks_backlog.json", "r") as f:
                tasks_backlog = json.load(f)
        except FileNotFoundError:
            pass
        for item in tasks_backlog:
            self.ui_tasks_backlog.append_item(item)

        tasks_selected: list[Item] = []
        try:
            with open("./tasks_selected.json", "r") as f:
                tasks_selected = json.load(f)
        except FileNotFoundError:
            pass
        for item in tasks_selected:
            self.ui_tasks_selected.append_item(item)

    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        if action == "open_create_task_screen":
            # For now, determine which lane a task should go, based on which lane
            # was selected on creation.
            # If I move the backlog to its own screen, then this can go away.
            if self.focused is None:
                return None
            if self.focused.id is None:
                return None
            if self.focused.id == "tasks_backlog":
                return True
            if self.focused.id == "tasks_selected":
                return True
            return None
        return True

    def on_key(self, event: events.Key) -> None:
        current_index = self.get_focused_lane_index()

        if event.key == "left":
            current_index -= 1
        elif event.key == "right":
            current_index += 1

        if current_index < 0:
            current_index = 0

        max_index = len(self.lane_ids) - 1
        if current_index > max_index:
            current_index = max_index

        id = self.lane_ids[current_index]
        target = self.query_one(f"#{id}")
        target.focus()

    def get_focused_lane_index(self) -> int:
        focused = self.focused
        if focused is None:
            return 0

        current_id = focused.id
        if current_id is None:
            return 0

        return self.lane_ids.index(current_id)
