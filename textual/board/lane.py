from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import ListView, ListItem, Label
from textual.reactive import reactive

from typing import TypedDict


class Item(TypedDict):
    id: str
    name: str


class Lane(Vertical):
    category: str
    title: str
    items: reactive[list[Item]] = reactive(list, recompose=True)
    ui: ListView

    def __init__(self, id: str, category: str, title: str, **kwargs):
        super().__init__(**kwargs)
        self.id = id
        self.category = category
        self.title = title

    def compose(self) -> ComposeResult:
        print("Lane - compose")
        yield Label(self.category)
        yield Label(self.title)
        self.ui = ListView(*[
            ListItem(Label(item['name'])) for item in self.items
        ])
        yield self.ui

    def on_focus(self) -> None:
        self.ui.focus()

    def append_item(self, item: Item):
        self.items.append(item)
        self.mutate_reactive(Lane.items)
