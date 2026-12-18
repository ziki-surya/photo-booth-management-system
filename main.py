"""Titik masuk aplikasi."""
from textual.app import App

from screens.login import LoginScreen


class PhotoBoothApp(App):
    TITLE = "Photo Booth Studio"
    BINDINGS = [("ctrl+q", "quit", "Keluar")]
    CSS = """
    Screen { align: center middle; }
    .box { width: 50; height: auto; border: round $accent; padding: 1 2; }
    .box Input, .box Button { width: 100%; margin-top: 1; }
    .box { max-height: 100%; overflow-y: auto; }
    .row Select { width: 1fr; }
    MenuScreen .box Button { margin-top: 0; }
    ReportScreen { align: left top; }
    TabbedContent { height: 1fr; }
    CrudScreen { align: left top; }
    .row { height: auto; }
    .row Input { width: 1fr; }
    .row Button { min-width: 10; margin-right: 1; }
    DataTable { height: 1fr; }
    """

    def on_mount(self) -> None:
        self.push_screen(LoginScreen())


if __name__ == "__main__":
    PhotoBoothApp().run()
