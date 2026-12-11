"""Kerangka layar CRUD. Layar turunan cukup mengisi model, FIELDS, dan validate()."""
import mysql.connector
from rich.text import Text
from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Button, DataTable, Footer, Header, Input

from screens.confirm import ConfirmDialog


class CrudScreen(Screen):
    BINDINGS = [("escape", "app.pop_screen", "Kembali")]
    model = None                              # modul di folder models/
    FIELDS: dict[str, str] = {}               # nama kolom -> label
    COLUMNS: dict[str, str] = {}
    selected_id: int | None = None

    def compose(self) -> ComposeResult:
        yield Header()
        yield Input(placeholder="Cari...", id="search")
        yield DataTable(cursor_type="row")
        with Horizontal(classes="row"):
            for key, label in self.FIELDS.items():
                yield Input(placeholder=label, id=key)
        with Horizontal(classes="row"):
            yield Button("Tambah", variant="success", id="add")
            yield Button("Ubah", variant="primary", id="edit")
            yield Button("Hapus", variant="error", id="remove")
            yield from self.extra_buttons()
            yield Button("Bersihkan", id="clear")
            yield Button("Kembali", id="back")
        yield Footer()

    def extra_buttons(self):
        return []

    def on_mount(self) -> None:
        self.query_one(DataTable).add_columns(*self.COLUMNS.values())
        self.refresh_table()

    def run_db(self, action, *args):
        """Jalankan query; kembalikan (berhasil, hasil)."""
        try:
            return True, action(*args)
        except mysql.connector.Error as error:
            messages = {1062: "Data sudah ada (duplikat)",
                        1451: "Tidak bisa dihapus: sudah dipakai di sesi foto"}
            self.notify(messages.get(error.errno, f"Database gagal: {error}"),
                        severity="error", markup=False)
            return False, None

    def refresh_table(self) -> None:
        ok, rows = self.run_db(self.model.search,
                               self.query_one("#search", Input).value.strip())
        self.rows = rows if ok else []
        table = self.query_one(DataTable)
        table.clear()
        for row in self.rows:
            table.add_row(*(Text(str(row[key])) for key in self.COLUMNS))
        self.clear_form()

    def clear_form(self) -> None:
        self.selected_id = None
        for key in self.FIELDS:
            self.query_one(f"#{key}", Input).value = ""

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id == "search":
            self.refresh_table()

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        row = self.rows[event.cursor_row]
        self.selected_id = row["id"]
        self.fill_form(row)

    def fill_form(self, row: dict) -> None:
        for key in self.FIELDS:
            self.query_one(f"#{key}", Input).value = str(row[key])

    def on_button_pressed(self, event: Button.Pressed) -> None:
        action = event.button.id
        if action == "back":
            self.app.pop_screen()
        elif action == "clear":
            self.clear_form()
        elif action == "add":
            self.save(None)
        elif self.selected_id is None:
            self.notify("Pilih baris di tabel dulu", severity="warning")
        elif action == "edit":
            self.save(self.selected_id)
        elif action == "remove":
            item_id = self.selected_id

            def done(yes: bool | None) -> None:
                if yes and self.run_db(self.model.delete, item_id)[0]:
                    self.notify("Data dihapus")
                    self.refresh_table()

            self.app.push_screen(ConfirmDialog(f"Hapus data ID {item_id}?"), done)
        else:
            self.extra_action(action)

    def save(self, item_id: int | None) -> None:
        data = {key: self.query_one(f"#{key}", Input).value.strip()
                for key in self.FIELDS}
        error = self.validate(data)
        if error:
            self.notify(error, severity="warning")
            return
        if item_id is None:
            ok, _ = self.run_db(self.model.create, data)
        else:
            ok, _ = self.run_db(self.model.update, item_id, data)
        if ok:
            self.notify("Data disimpan")
            self.refresh_table()

    def validate(self, data: dict) -> str | None:
        return None

    def extra_action(self, action: str) -> None:
        pass
