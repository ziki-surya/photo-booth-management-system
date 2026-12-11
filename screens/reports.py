"""Layar laporan: satu tab untuk setiap query."""
import mysql.connector
from rich.text import Text
from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import (Button, DataTable, Footer, Header, TabbedContent,
                             TabPane)

from models import report


class ReportScreen(Screen):
    BINDINGS = [("escape", "app.pop_screen", "Kembali")]

    def compose(self) -> ComposeResult:
        yield Header()
        with TabbedContent():
            for title in report.REPORTS:
                with TabPane(title):
                    yield DataTable(name=title)
        yield Button("Kembali", id="back")
        yield Footer()

    def on_mount(self) -> None:
        try:
            for table in self.query(DataTable):
                columns, rows = report.run(table.name)
                table.add_columns(*columns)
                for row in rows:
                    table.add_row(*(Text(str(row[c])) for c in columns))
        except mysql.connector.Error as error:
            self.notify(f"Database gagal: {error}", severity="error", markup=False)

    def on_button_pressed(self) -> None:
        self.app.pop_screen()
