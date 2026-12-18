"""Layar login."""
import mysql.connector
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Button, Footer, Header, Input, Label

from screens.menu import MenuScreen
from services.auth import login


class LoginScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(classes="box"):
            yield Label("LOGIN ADMIN")
            yield Input(placeholder="Username", id="username")
            yield Input(placeholder="Password", password=True, id="password")
            yield Button("Masuk", variant="primary", id="masuk")
            yield Button("Keluar", variant="error", id="keluar")
        yield Footer()

    def on_input_submitted(self) -> None:  # tombol Enter
        self.try_login()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "keluar":
            self.app.exit()
        else:
            self.try_login()

    def try_login(self) -> None:
        username = self.query_one("#username", Input).value.strip()
        password_input = self.query_one("#password", Input)
        if not username or not password_input.value:
            self.notify("Username dan password wajib diisi", severity="warning")
            return
        try:
            user = login(username, password_input.value)
        except mysql.connector.Error as error:
            self.notify(f"Database gagal: {error}", severity="error", markup=False)
            return
        password_input.value = ""
        if user:
            self.app.push_screen(MenuScreen(user))
        else:
            self.notify("Username atau password salah", severity="error")
