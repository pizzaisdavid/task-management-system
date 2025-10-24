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
# https://mathspp.com/blog/textual-tutorial-build-a-todo-app-in-python
#
################################################################################

from textual.app import App
from kanban_board import KanbanBoardScreen


class Main(App):

    SCREENS = {
        "kanban_board": KanbanBoardScreen
    }

    def on_mount(self) -> None:
        self.app.push_screen("kanban_board")


if __name__ == "__main__":
    Main().run()
