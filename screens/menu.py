"""Menu utama. Modul lain disambungkan di sini pada tahap berikutnya."""
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Button, Footer, Header, Label

from screens.customers import CustomerScreen
from screens.gallery import GalleryScreen
from screens.packages import PackageScreen
from screens.reports import ReportScreen
from screens.sessions import SessionScreen
from screens.templates import TemplateScreen
from screens.transactions import TransactionScreen


class MenuScreen(Screen):
    def __init__(self, user: dict) -> None:
        super().__init__()
        self.user = user

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(classes="box"):
            yield Label(f"Selamat datang, {self.user['full_name']}", markup=False)
            yield Button("Pelanggan", variant="primary", id="customers")
            yield Button("Paket Foto", variant="primary", id="packages")
            yield Button("Template", variant="primary", id="templates")
            yield Button("Sesi Foto", variant="success", id="sessions")
            yield Button("Galeri", variant="success", id="gallery")
            yield Button("Transaksi", variant="success", id="transactions")
            yield Button("Laporan", variant="primary", id="reports")
            yield Button("Logout", variant="warning", id="logout")
            yield Button("Keluar", variant="error", id="keluar")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "customers":
            self.app.push_screen(CustomerScreen())
        elif event.button.id == "packages":
            self.app.push_screen(PackageScreen())
        elif event.button.id == "templates":
            self.app.push_screen(TemplateScreen())
        elif event.button.id == "sessions":
            self.app.push_screen(SessionScreen(self.user["id"]))
        elif event.button.id == "gallery":
            self.app.push_screen(GalleryScreen())
        elif event.button.id == "transactions":
            self.app.push_screen(TransactionScreen())
        elif event.button.id == "reports":
            self.app.push_screen(ReportScreen())
        elif event.button.id == "logout":
            self.app.pop_screen()
        else:
            self.app.exit()
