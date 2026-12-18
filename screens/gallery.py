"""Galeri: cari, filter tanggal, buka, dan hapus foto."""
import os
from datetime import datetime

from rich.text import Text
from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.widgets import Button, DataTable, Footer, Header, Input

from models import gallery
from screens.confirm import ConfirmDialog
from screens.crud import CrudScreen
from services.camera import BASE_DIR, remove_files


def valid_date(text: str) -> bool:
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


class GalleryScreen(CrudScreen):
    model = gallery
    COLUMNS = {"id": "ID", "session_id": "Sesi", "customer_name": "Pelanggan",
               "package_name": "Paket", "status": "Status", "photo_type": "Jenis",
               "taken_at": "Waktu", "file_path": "File"}

    def compose(self) -> ComposeResult:
        yield Header()
        yield Input(placeholder="Cari nama pelanggan...", id="search")
        yield Input(placeholder="Tanggal YYYY-MM-DD, lalu Enter", id="date")
        yield DataTable(cursor_type="row")
        with Horizontal(classes="row"):
            yield Button("Buka foto", variant="primary", id="open")
            yield Button("Hapus", variant="error", id="delete_photo")
            yield Button("Kembali", id="back")
        yield Footer()

    def refresh_table(self) -> None:
        date = self.query_one("#date", Input).value.strip()
        keyword = self.query_one("#search", Input).value.strip()
        ok, rows = self.run_db(gallery.search, keyword,
                               date if valid_date(date) else "")
        self.rows = rows if ok else []
        table = self.query_one(DataTable)
        table.clear()
        for row in self.rows:
            table.add_row(*(Text(str(row[key])) for key in self.COLUMNS))
        self.selected_id = None

    def fill_form(self, row: dict) -> None:
        pass  # galeri tidak memiliki form

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id != "date":
            return
        date = event.value.strip()
        if date and not valid_date(date):
            self.notify("Format tanggal: YYYY-MM-DD", severity="warning")
        self.refresh_table()

    def extra_action(self, action: str) -> None:
        row = next(r for r in self.rows if r["id"] == self.selected_id)
        if action == "open":
            self.open_photo(row["file_path"])
            return

        def done(yes: bool | None) -> None:
            if yes and self.run_db(gallery.delete, row["id"])[0]:
                try:
                    remove_files([row["file_path"]])
                    self.notify("Foto dihapus")
                except OSError:
                    self.notify("Data terhapus, tetapi file sedang dipakai",
                                severity="warning")
                self.refresh_table()

        self.app.push_screen(ConfirmDialog(f"Hapus foto ID {row['id']}?"), done)

    def open_photo(self, file_path: str) -> None:
        path = BASE_DIR / file_path
        if not path.exists():
            self.notify("File foto tidak ditemukan", severity="error")
            return
        try:
            os.startfile(path)  # khusus Windows
        except (AttributeError, OSError):
            self.notify(f"Buka manual: {path}", markup=False)
