"""Menggabungkan foto menjadi photo strip sesuai template (Pillow)."""
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageOps

from config import STRIP_FORMAT, STRIP_PHOTO_SIZE

BASE_DIR = Path(__file__).resolve().parent.parent
FOOTER = 110  # tinggi area teks di bawah foto


def make_strip(session_id: int, paths: list[str], template: dict) -> str:
    """Susun foto dari atas ke bawah, kembalikan path file hasil."""
    width, height = STRIP_PHOTO_SIZE
    border, spacing = template["border_width"], template["spacing"]
    count = len(paths)
    size = (width + 2 * border,
            2 * border + count * height + (count - 1) * spacing + FOOTER)
    background = ImageColor.getrgb(template["background_color"])
    strip = Image.new("RGB", size, background)
    draw = ImageDraw.Draw(strip)
    # Teks hitam di latar terang, putih di latar gelap.
    color = "black" if sum(background) > 382 else "white"

    for index, path in enumerate(paths):
        top = border + index * (height + spacing)
        with Image.open(BASE_DIR / path) as photo:
            strip.paste(ImageOps.fit(photo.convert("RGB"), (width, height)),
                        (border, top))
        draw.rectangle((border, top, border + width - 1, top + height - 1),
                       outline=color, width=2)

    lines = [template["decoration"] or "Photo Booth Studio",
             datetime.now().strftime("%d-%m-%Y")]
    for number, line in enumerate(lines):
        y = size[1] - border - FOOTER + 35 + number * 40
        draw.text((size[0] // 2, y), line, fill=color, anchor="mm",
                  font=ImageFont.load_default(size=28))

    folder = BASE_DIR / "storage" / "generated"
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    output = folder / f"strip_{session_id}_{stamp}.{STRIP_FORMAT}"
    strip.save(output)
    return output.relative_to(BASE_DIR).as_posix()
