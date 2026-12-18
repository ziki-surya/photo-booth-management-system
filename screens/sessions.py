"""Sesi foto. Event ditangani CrudScreen; di sini hanya form yang berbeda."""
import os

import cv2
from rich.text import Text
from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.widgets import Button, DataTable, Footer, Header, Input, Select

from models import photo, session
from screens.confirm import ConfirmDialog
from screens.crud import CrudScreen
from services.camera import BASE_DIR, CameraError, capture_photos, remove_files
from services.photo_strip import make_strip

LABELS = {"customer_id": "Pelanggan", "package_id": "Paket",
          "template_id": "Template"}
STATUSES = ["pending", "berlangsung", "selesai", "batal"]


class SessionScreen(CrudScreen):
    model = session
    COLUMNS = {"id": "ID", "customer_name": "Pelanggan", "package_name": "Paket",
               "template_name": "Template", "photo_count": "Foto",
               "status": "Status", "session_date": "Tanggal"}

    def __init__(self, user_id: int) -> None:
        super().__init__()
        self.user_id = user_id
        self.choices: dict[str, list[dict]] = {}

    def compose(self) -> ComposeResult:
        ok, choices = self.run_db(session.options)
        self.choices = choices if ok else {key: [] for key in LABELS}
        yield Header()
        yield Input(placeholder="Cari nama pelanggan...", id="search")
        yield DataTable(cursor_type="row")
        with Horizontal(classes="row"):
            for key, label in LABELS.items():
                yield Select([(Text(r["name"]), r["id"]) for r in self.choices[key]],
                             prompt=label, id=key)
        with Horizontal(classes="row"):
            yield Input(placeholder="Jumlah foto", id="photo_count")
            yield Select([(s, s) for s in STATUSES], prompt="Status", id="status")
        with Horizontal(classes="row"):
            yield Button("Buat sesi", variant="success", id="add")
            yield Button("Ubah", variant="primary", id="edit")
            yield Button("Batalkan sesi", variant="error", id="cancel")
            yield Button("Bersihkan", id="clear")
            yield Button("Kembali", id="back")
        with Horizontal(classes="row"):
            yield Button("Ambil foto", variant="warning", id="capture")
            yield Button("Buat photo strip", variant="warning", id="strip")
        yield Footer()

    def clear_form(self) -> None:
        self.selected_id = None
        self.query_one("#photo_count", Input).value = ""
        for select in self.query(Select):
            select.clear()

    def fill_form(self, row: dict) -> None:
        self.query_one("#photo_count", Input).value = str(row["photo_count"])
        for key in (*LABELS, "status"):
            valid = [r["id"] for r in self.choices.get(key, [])] or STATUSES
            if row[key] in valid:  # paket nonaktif tidak ada di pilihan
                self.query_one(f"#{key}", Select).value = row[key]

    def save(self, item_id: int | None) -> None:
        data = {key: self.query_one(f"#{key}", Select).value
                for key in (*LABELS, "status")}
        if item_id is None and not isinstance(data["status"], str):
            data["status"] = "pending"
        if not all(isinstance(data[key], int) for key in LABELS) \
                or not isinstance(data["status"], str):
            self.notify("Lengkapi semua pilihan", severity="warning")
            return
        count = self.query_one("#photo_count", Input).value.strip()
        package = next(r for r in self.choices["package_id"]
                       if r["id"] == data["package_id"])
        template = next(r for r in self.choices["template_id"]
                        if r["id"] == data["template_id"])
        low, high = template["frame_count"], package["max_photos"]
        if not (count.isdecimal() and low <= int(count) <= high):
            self.notify(f"Jumlah foto harus {low}-{high}", severity="warning")
            return
        data.update(photo_count=int(count), user_id=self.user_id)
        if item_id is None:
            ok, _ = self.run_db(session.create, data)
        else:
            ok, _ = self.run_db(session.update, item_id, data)
        if ok:
            self.notify("Sesi disimpan")
            self.refresh_table()

    def take_photos(self) -> None:
        row = next(r for r in self.rows if r["id"] == self.selected_id)
        if row["status"] not in ("pending", "berlangsung"):
            self.notify("Sesi sudah selesai atau batal", severity="warning")
            return
        try:
            # UI terminal menunggu sampai jendela kamera ditutup.
            paths = capture_photos(row["id"], row["photo_count"])
        except (CameraError, cv2.error, OSError) as error:
            self.notify(str(error), severity="error", markup=False)
            return
        if self.run_db(photo.save_session_photos, row["id"], paths)[0]:
            self.notify(f"{len(paths)} foto disimpan")
            self.refresh_table()
        else:
            remove_files(paths)

    def build_strip(self) -> None:
        ok, result = self.run_db(photo.strip_data, self.selected_id)
        if not ok:
            return
        template, paths = result
        if len(paths) < template["frame_count"]:
            self.notify("Foto belum cukup, ambil foto dulu", severity="warning")
            return
        try:
            output = make_strip(self.selected_id, paths, template)
        except (OSError, ValueError) as error:
            self.notify(f"Gagal membuat strip: {error}",
                        severity="error", markup=False)
            return
        if not self.run_db(photo.save_strip, self.selected_id, output)[0]:
            remove_files([output])
            return
        self.notify(f"Tersimpan: {output}", markup=False)
        if hasattr(os, "startfile"):  # Windows: buka dengan penampil gambar
            try:
                os.startfile(BASE_DIR / output)
            except OSError:
                self.notify("Buka file strip secara manual", severity="warning")

    def extra_action(self, action: str) -> None:
        if action == "strip":
            self.build_strip()
            return
        if action == "capture":
            self.take_photos()
            return
        item_id = self.selected_id

        def done(yes: bool | None) -> None:
            if yes and self.run_db(session.cancel, item_id)[0]:
                self.notify("Sesi dibatalkan")
                self.refresh_table()

        self.app.push_screen(
            ConfirmDialog(f"Batalkan sesi ID {item_id}?", "Ya, batalkan"), done)
