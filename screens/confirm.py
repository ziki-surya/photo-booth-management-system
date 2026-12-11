"""Dialog konfirmasi: mengembalikan True jika pengguna setuju."""
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import ModalScreen
from textual.widgets import Button, Label


class ConfirmDialog(ModalScreen[bool]):
    def __init__(self, message: str, yes_label: str = "Ya, hapus") -> None:
        super().__init__()
        self.message = message
        self.yes_label = yes_label

    def compose(self) -> ComposeResult:
        with Vertical(classes="box"):
            yield Label(self.message, markup=False)
            yield Button("Batal", id="no")
            yield Button(self.yes_label, variant="error", id="yes")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.dismiss(event.button.id == "yes")
