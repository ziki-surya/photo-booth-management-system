"""Webcam dengan OpenCV. Preview dan review tampil di jendela terpisah."""
import math
import time
from datetime import datetime
from pathlib import Path

import cv2

from config import CAMERA_INDEX, COUNTDOWN_SECONDS

BASE_DIR = Path(__file__).resolve().parent.parent
WINDOW = "Photo Booth"


class CameraError(Exception):
    pass


def _show(image, text: str) -> int:
    """Tampilkan gambar + teks, kembalikan tombol yang ditekan."""
    view = image.copy()
    for color, thickness in (((0, 0, 0), 5), ((255, 255, 255), 2)):
        cv2.putText(view, text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, color, thickness)
    cv2.imshow(WINDOW, view)
    key = cv2.waitKey(30) & 0xFF
    if key == 27 or cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
        raise CameraError("Pengambilan foto dibatalkan")
    return key


def _take_one(camera, label: str):
    """Countdown, ambil satu foto, lalu minta persetujuan."""
    while True:
        end = time.monotonic() + COUNTDOWN_SECONDS
        while True:
            ok, frame = camera.read()
            if not ok:
                raise CameraError("Webcam gagal membaca gambar")
            frame = cv2.flip(frame, 1)  # seperti cermin
            remaining = end - time.monotonic()
            if remaining <= 0:
                break
            _show(frame, f"{label}  {math.ceil(remaining)}")
        while True:
            key = _show(frame, f"{label}  Y = simpan, R = ulang")
            if key == ord("y"):
                return frame
            if key == ord("r"):
                break


def capture_photos(session_id: int, total: int) -> list[str]:
    """Ambil `total` foto. File baru ditulis setelah semua foto disetujui."""
    camera = cv2.VideoCapture(CAMERA_INDEX)
    try:
        if not camera.isOpened():
            raise CameraError("Webcam tidak terdeteksi atau sedang dipakai")
        cv2.namedWindow(WINDOW)
        cv2.setWindowProperty(WINDOW, cv2.WND_PROP_TOPMOST, 1)
        frames = [_take_one(camera, f"Foto {i}/{total}")
                  for i in range(1, total + 1)]
    finally:
        camera.release()
        cv2.destroyAllWindows()

    folder = BASE_DIR / "storage" / "photos" / f"session_{session_id}"
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    paths = []
    for number, frame in enumerate(frames, 1):
        ok, buffer = cv2.imencode(".jpg", frame)
        if not ok:
            raise CameraError("Foto gagal disimpan")
        path = folder / f"{stamp}_{number}.jpg"
        path.write_bytes(buffer.tobytes())  # aman untuk path non-ASCII
        paths.append(path.relative_to(BASE_DIR).as_posix())
    return paths


def remove_files(paths: list[str]) -> None:
    for path in paths:
        (BASE_DIR / path).unlink(missing_ok=True)
