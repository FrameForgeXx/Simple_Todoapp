import flet as ft
from flet import (
      Column,
      Row,
      Container,
      TextField,
      FloatingActionButton,
      Icons,
      View,
      CrossAxisAlignment,
      MainAxisAlignment,
      Colors,
      Text
)

from userctrls import TodoApp
from userctrls import Task

def main(page: ft.Page):
    page.title = "To do App"
    page.horizontal_alignment = CrossAxisAlignment.CENTER
    page.vertical_alignment = MainAxisAlignment.CENTER
    page.padding = 20

#created application instance
    todo = TodoApp()
    page.add(
        Text("TodoApp", size=26,
            weight=ft.FontWeight.BOLD),
        Text("Welcome to my Simple to do app",
                size=18),
        Container(
            padding=10,
            bgcolor=Colors.BLUE_ACCENT_400,
            border_radius=20,
            height=300,
            content = todo
        )
    )

ft.app(main)