"""CRUD transaksi dan struk. Total dihitung dari harga paket."""
from pathlib import Path

from rich.text import Text
from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.widgets import Button, DataTable, Footer, Header, Input, Select

from models import transaction
from screens.crud import CrudScreen

CHOICES = {"method": ["Cash", "QRIS", "Transfer"],
           "status": ["belum_bayar", "lunas", "batal"]}
FOLDER = Path(__file__).resolve().parent.parent / "storage" / "generated"


class TransactionScreen(CrudScreen):
    model = transaction
    COLUMNS = {"id": "ID", "session_id": "Sesi", "customer_name": "Pelanggan",
               "package_name": "Paket", "amount": "Total", "method": "Metode",
               "status": "Status", "created_at": "Tanggal"}

    def compose(self) -> ComposeResult:
        ok, sessions = self.run_db(transaction.session_options)
        self.sessions = {s["id"]: s for s in sessions} if ok else {}
        yield Header()
        yield Input(placeholder="Cari nama pelanggan...", id="search")
        yield DataTable(cursor_type="row")
        with Horizontal(classes="row"):
            yield Select(
                [(Text(f"#{i} {s['customer_name']} - {s['package_name']} "
                       f"(Rp{s['price']:,.0f})"), i)
                 for i, s in self.sessions.items()],
                prompt="Sesi foto", id="session_id")
        with Horizontal(classes="row"):
            for key, values in CHOICES.items():
                yield Select([(v, v) for v in values], prompt=key.title(), id=key)
        with Horizontal(classes="row"):
            yield Button("Tambah", variant="success", id="add")
            yield Button("Ubah", variant="primary", id="edit")
            yield Button("Hapus", variant="error", id="remove")
            yield Button("Struk", variant="warning", id="receipt")
            yield Button("Bersihkan", id="clear")
            yield Button("Kembali", id="back")
        yield Footer()

    def clear_form(self) -> None:
        self.selected_id = None
        for select in self.query(Select):
            select.clear()

    def fill_form(self, row: dict) -> None:
        if row["session_id"] in self.sessions:
            self.query_one("#session_id", Select).value = row["session_id"]
        for key in CHOICES:
            self.query_one(f"#{key}", Select).value = row[key]

    def selected_row(self) -> dict | None:
        return next((r for r in self.rows if r["id"] == self.selected_id), None)

    def save(self, item_id: int | None) -> None:
        data = {s.id: s.value for s in self.query(Select)}
        if not (isinstance(data["session_id"], int)
                and all(isinstance(data[k], str) for k in CHOICES)):
            self.notify("Pilih sesi, metode, dan status", severity="warning")
            return
        old = self.selected_row() if item_id else None
        if old and old["session_id"] == data["session_id"]:
            data["amount"] = old["amount"]  # harga saat transaksi dibuat
        else:
            data["amount"] = self.sessions[data["session_id"]]["price"]
        if item_id is None:
            ok, _ = self.run_db(transaction.create, data)
        else:
            ok, _ = self.run_db(transaction.update, item_id, data)
        if ok:
            self.notify(f"Transaksi disimpan: Rp{data['amount']:,.0f}")
            self.refresh_table()

    def extra_action(self, action: str) -> None:
        row = self.selected_row()
        text = "\n".join([
            "PHOTO BOOTH STUDIO", f"Struk  : #{row['id']}",
            f"Tanggal: {row['created_at']}",
            f"Nama   : {row['customer_name']}", f"Paket  : {row['package_name']}",
            f"Total  : Rp{row['amount']:,.0f}",
            f"Metode : {row['method']}", f"Status : {row['status']}"])
        try:
            FOLDER.mkdir(parents=True, exist_ok=True)
            (FOLDER / f"struk_{row['id']}.txt").write_text(text, encoding="utf-8")
        except OSError as error:
            self.notify(str(error), severity="error", markup=False)
            return
        self.notify(text, title="Struk tersimpan di storage/generated",
                    timeout=10, markup=False)
