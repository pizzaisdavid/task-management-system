
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.events import Event, Key
from textual.message import Message
from textual.widgets import ListView, ListItem, Static, Tabs


class TodoList(Vertical, can_focus=True):

    content: ListView

    class Right(Message):
        pass

    class Left(Message):
        pass

    def __init__(self, entries):
        super().__init__()
        self.content = ListView(*[ListItem(Static(e)) for e in entries])

    def compose(self) -> ComposeResult:
        yield Static("TODO")
        yield self.content

    def on_key(self, event: Key) -> None:
        print(event.key)
        if event.key == "right":
            self.post_message(self.Right())
            event.stop()
        if event.key == "left":
            self.post_message(self.Left())
            event.stop()

    def on_focus(self) -> None:
        self.content.focus()


class DoneList(Vertical, can_focus=True):

    content: ListView

    class Right(Message):
        pass

    class Left(Message):
        pass

    def __init__(self, entries):
        super().__init__()
        self.content = ListView(*[ListItem(Static(e)) for e in entries])

    def compose(self) -> ComposeResult:
        yield Static("DONE")
        yield self.content

    def on_key(self, event: Key) -> None:
        print(event.key)
        if event.key == "right":
            self.post_message(self.Right())
            event.stop()
        if event.key == "left":
            self.post_message(self.Left())
            event.stop()

    def on_focus(self) -> None:
        self.content.focus()


class Main(App):

    todo_list: TodoList
    done_list: DoneList

    def __init__(self):
        super().__init__()
        self.todo_list = TodoList(
            entries=[
                "wash dog",
                "pick apples",
                "do dishes"
            ]
        )
        self.done_list = DoneList(
            entries=[
                "adopt dog",
                "plant apple tree",
                "cook soup"
            ]
        )

    def compose(self) -> ComposeResult:
        with Horizontal():
            yield self.todo_list
            yield self.done_list

    def on_todo_list_right(self, event: Event):
        print("on_todo_list_right")
        self.done_list.focus()
        event.stop()

    def on_done_list_left(self, event: Event):
        print("on_done_list_left")
        self.todo_list.focus()
        event.stop()


if __name__ == "__main__":
    Main().run()
