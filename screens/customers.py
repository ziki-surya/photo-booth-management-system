"""CRUD pelanggan dan riwayat sesi."""
from textual.widgets import Button

from models import customer
from screens.crud import CrudScreen


class CustomerScreen(CrudScreen):
    model = customer
    FIELDS = {"name": "Nama", "phone": "Nomor telepon"}
    COLUMNS = {"id": "ID", "name": "Nama", "phone": "Telepon",
               "registered_at": "Terdaftar"}

    def extra_buttons(self):
        return [Button("Riwayat", id="history")]

    def validate(self, data: dict) -> str | None:
        if not 1 <= len(data["name"]) <= 100:
            return "Nama wajib diisi (maks. 100 karakter)"
        phone = data["phone"]
        if not (phone.isdigit() and 8 <= len(phone) <= 15):
            return "Telepon harus 8-15 digit angka"
        return None

    def extra_action(self, action: str) -> None:
        ok, rows = self.run_db(customer.history, self.selected_id)
        if ok:
            lines = [f"{r['session_date']} | {r['package_name']} | {r['status']}"
                     for r in rows]
            self.notify("\n".join(lines) or "Belum ada sesi",
                        title="Riwayat sesi", timeout=10, markup=False)
