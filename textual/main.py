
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
