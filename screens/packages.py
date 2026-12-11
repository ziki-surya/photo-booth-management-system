"""CRUD paket foto."""
from models import package
from screens.crud import CrudScreen


class PackageScreen(CrudScreen):
    model = package
    FIELDS = {"name": "Nama paket", "price": "Harga", "max_photos": "Maks. foto"}
    COLUMNS = {"id": "ID", "name": "Paket", "price": "Harga",
               "max_photos": "Maks. foto"}

    def validate(self, data: dict) -> str | None:
        if not 1 <= len(data["name"]) <= 80:
            return "Nama paket wajib diisi (maks. 80 karakter)"
        try:
            price = float(data["price"])
            max_photos = int(data["max_photos"])
        except ValueError:
            return "Harga dan maks. foto harus angka"
        if not 0 <= price < 100_000_000 or not 1 <= max_photos <= 100:
            return "Harga 0-99999999, maks. foto 1-100"
        return None
