
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.events import Event

from active_tasks import ActiveTasksComponent, ActiveTasksService
from steps import StepsPanel


class Main(App):

    active_tasks: ActiveTasksComponent
    steps: StepsPanel

    def __init__(self):
        super().__init__()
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

    def compose(self) -> ComposeResult:
        with Horizontal():
            yield self.active_tasks
            yield self.steps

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
