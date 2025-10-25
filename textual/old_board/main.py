
from textual import events
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Footer

from old_board.lane import Lane
from tasks.tasks_service import TasksService
from old_create_task import CreateTaskScreen, Task


class Main(Screen):

    BINDINGS = [
        Binding(
            key='t',
            action='open_create_task_screen',
            description='Create task'
        ),
    ]

    def action_open_create_task_screen(self) -> None:
        def callback(task: Task | None) -> None:
            if task is None:
                return
            print('BOOOOOOONNNNNNNNNNNNNNNNNNNKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK')
            print(task['name'])
            print(task['id'])
        # self.app.push_screen(CreateTaskScreen(), callback)

    ui_tasks_selected: Lane
    ui_steps_actionable: Lane
    ui_steps_needs_lucia: Lane
    ui_steps_waiting_for_external: Lane

    def compose(self) -> ComposeResult:
        print("Board - compose")
        self.ui_tasks_selected = Lane(
            id='tasks_selected',
            category='tasks',
            title='selected'
        )
        self.ui_steps_actionable = Lane(
            id='steps_actionable',
            category='steps',
            title='actionable'
        )
        self.ui_steps_needs_lucia = Lane(
            id='steps_needs_lucia',
            category='steps',
            title='needs Lucia'
        )
        self.ui_steps_waiting_for_external = Lane(
            id='steps_waiting_for_external',
            category='steps',
            title='waiting for external'
        )

        with Horizontal():
            yield self.ui_tasks_selected
            yield self.ui_steps_actionable
            yield self.ui_steps_needs_lucia
            yield self.ui_steps_waiting_for_external
        yield Footer()

    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        if action == 'open_create_task_screen':
            # For now, determine which lane a task should go, based on which lane
            # was selected on creation.
            # If I move the backlog to its own screen, then this can go away.
            if self.focused is None:
                return None
            if self.focused.id is None:
                return None
            if self.focused.id == self.ui_tasks_selected.id:
                return True
            return None
        return True

    def on_key(self, event: events.Key) -> None:
        if event.key == 'left':
            focused = self.focused

            if focused is None:
                return

            current_id = focused.id
            if current_id is None:
                return

            if current_id == self.ui_tasks_selected.id:
                pass  # don't wrap around
            elif current_id == self.ui_steps_actionable.id:
                self.ui_tasks_selected.focus()
            elif current_id == self.ui_steps_needs_lucia.id:
                self.ui_steps_actionable.focus()
            elif current_id == self.ui_steps_waiting_for_external.id:
                self.ui_steps_needs_lucia.focus()

        if event.key == 'right':
            focused = self.focused

            if focused is None:
                return

            current_id = focused.id
            if current_id is None:
                return

            print(
                "current_id",
                current_id
            )
            print(
                "self.ui_tasks_selected.id",
                self.ui_tasks_selected.id
            )
            if current_id == self.ui_tasks_selected.id:
                print("focus actionable")
                self.ui_steps_actionable.focus()
            elif current_id == self.ui_steps_actionable.id:
                self.ui_steps_needs_lucia.focus()
            elif current_id == self.ui_steps_needs_lucia.id:
                self.ui_steps_waiting_for_external.focus()
            elif current_id == self.ui_steps_waiting_for_external.id:
                pass  # don't wrap around
