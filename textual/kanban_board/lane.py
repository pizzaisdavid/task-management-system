from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import ListView, ListItem, Label
from textual.reactive import reactive

from typing import TypedDict


class Item(TypedDict):
    id: str
    name: str


class Lane(Vertical):
    id_temp: str
    category: str
    title: str
    items: reactive[list[Item]] = reactive(list, recompose=True)

    def __init__(self, id: str, category: str, title: str, **kwargs):
        super().__init__(**kwargs)
        self.id_temp = id
        self.category = category
        self.title = title

    def compose(self) -> ComposeResult:
        yield Label(self.category)
        yield Label(self.title)
        yield ListView(*[ListItem(Label(item['name'])) for item in self.items], id=self.id_temp)

    def append_item(self, item: Item):
        self.items.append(item)
        self.mutate_reactive(Lane.items)
