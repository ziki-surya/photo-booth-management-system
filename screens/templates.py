"""CRUD template photo booth."""
import re

from models import template
from screens.crud import CrudScreen


class TemplateScreen(CrudScreen):
    model = template
    FIELDS = {"name": "Nama", "frame_count": "Frame 1-4",
              "background_color": "#RRGGBB", "decoration": "Dekorasi",
              "border_width": "Border", "spacing": "Jarak"}
    COLUMNS = {"id": "ID", **FIELDS}

    def validate(self, data: dict) -> str | None:
        if not 1 <= len(data["name"]) <= 80:
            return "Nama wajib diisi (maks. 80 karakter)"
        if data["frame_count"] not in ("1", "2", "3", "4"):
            return "Jumlah frame harus 1-4"
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", data["background_color"]):
            return "Warna harus format #RRGGBB"
        if len(data["decoration"]) > 100:
            return "Dekorasi maks. 100 karakter"
        for key in ("border_width", "spacing"):
            if not (data[key].isdecimal() and int(data[key]) <= 100):
                return "Border dan jarak harus angka 0-100"
        return None
