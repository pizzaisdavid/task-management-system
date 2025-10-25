################################################################################
#
# Functional specification:
#   This program is a task management system for non-recurring tasks.
#   Specifically designed for people whose attention is divided thoughout the
#   day, or where they can only dedicate a few minutes at a time to making
#   progress between other work.
#
#   It acknowledges that figuring out the steps of a task is often a task in it
#   of itself. And that you often don't know them all before starting.
#
#   And that figuring out what you want (or should) do right now is a task too.
#   And that prioritizing and untangling dependencies is also a task too.
#
#   The tiniest unit of work should progress a task and feel good.
#
#
# Setup:
#   1) Create a virtual environment.
#        python -m venv venv

#   2) Activate the virtual environment.
#        On Windows in PowerShell:
#          .\venv\Scripts\activate
#        On Linux:
#          source ./venv/bin/activate
#
#   3) Install dependencies:
#        pip install -r requirements.txt
#
# For usage on Windows:
#   1) Open Terminal
#   2) Open the project.
#   3) .\.venv\Scripts\activate
#   4) python .\main.py
#
# For debugging:
#   textual console
#   textual run --dev .\main.py
#
# For adding a dependency:
#   pip install x
#   pip freeze > requirements.txt
#
# https://mathspp.com/blog/textual-tutorial-build-a-todo-app-in-python
#
################################################################################

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.events import Event
from textual.widgets import Footer

from active_tasks import ActiveTasksComponent, ActiveTasksService, TaskCreationScreen, Task
from steps import StepsPanel


class Main(App):

    BINDINGS = [
        Binding(
            key='escape',
            action='exit',
            description='Exit',
            show=False
        ),
        Binding(
            key='t',
            action='open_create_task_screen',
            description='Create task',
            priority=True
        ),
    ]

    active_tasks: ActiveTasksComponent
    steps: StepsPanel

    def __init__(self):
        super().__init__()

    def compose(self) -> ComposeResult:
        print("COMPPPPPPPPPPPPPPPPPOOOOOOOOOOOOOOOSEEEEEEEEEEEEEEEEEEEEEEEEEEE")
        self.active_tasks = ActiveTasksComponent(
            entries=ActiveTasksService.get_all()
        )
        self.steps = StepsPanel(
            entries=[
                'adopt dog',
                'plant apple tree',
                'cook soup'
            ]
        )
        with Horizontal():
            yield self.active_tasks
            yield self.steps
        yield Footer()

        self.active_tasks.focus()

    def action_open_create_task_screen(self) -> None:
        def callback(task: bool | None) -> None:
            if not task:
                return
            self.refresh(recompose=True)
        self.app.push_screen(TaskCreationScreen(), callback)

    def on_active_tasks_component_outbound_right(self, event: Event):
        print('on_active_tasks_component_outbound_right')
        self.steps.focus()
        event.stop()

    def on_steps_panel_outbound_left(self, event: Event):
        print('on_steps_panel_outbound_left')
        self.active_tasks.focus()
        event.stop()


if __name__ == '__main__':
    Main().run()
