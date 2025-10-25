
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

