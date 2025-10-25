

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.events import Key
from textual.message import Message
from textual.widgets import ListView, ListItem, Static


class StepsPanel(Vertical, can_focus=True):

    content: ListView

    class OutboundRight(Message):
        pass

    class OutboundLeft(Message):
        pass

    def __init__(self, entries):
        super().__init__()
        self.content = ListView(*[ListItem(Static(e)) for e in entries])

    def compose(self) -> ComposeResult:
        yield Static('steps')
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
