"""Render two clearly labeled Pehelwan autonomy concept videos.

The first diagram illustrates an AI and autonomy architecture; the second
illustrates its proposed first agricultural application. Neither depicts
tested autonomy, plant recognition, sowing, or spraying on the actual machine.
"""

from __future__ import annotations

from pathlib import Path
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
WIDTH, HEIGHT = 960, 540
FPS, DURATION = 20, 7
NIGHT = (11, 18, 14)
PANEL = (21, 38, 27)
CREAM = (239, 239, 232)
LIME = (216, 239, 101)
MUTED = (154, 178, 153)
ORANGE = (240, 173, 94)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    names = ["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]
    for name in names:
        path = Path("C:/Windows/Fonts") / name
        if path.exists():
            return ImageFont.truetype(path, size)
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)


FONTS = {size: font(size) for size in (14, 16, 18, 22, 28, 36)}
BOLD = {size: font(size, True) for size in (14, 16, 18, 22, 28, 36)}


def ease(value: float) -> float:
    value = max(0.0, min(1.0, value))
    return value * value * (3.0 - 2.0 * value)


def canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", (WIDTH, HEIGHT), NIGHT)
    draw = ImageDraw.Draw(image)
    for x in range(0, WIDTH, 48):
        draw.line((x, 0, x, HEIGHT), fill=(23, 36, 27), width=1)
    for y in range(0, HEIGHT, 48):
        draw.line((0, y, WIDTH, y), fill=(23, 36, 27), width=1)
    return image, draw


def header(draw: ImageDraw.ImageDraw, eyebrow: str, title: str) -> None:
    draw.rectangle((54, 42, 60, 48), fill=LIME)
    draw.text((73, 35), eyebrow, font=BOLD[14], fill=LIME)
    draw.text((54, 63), title, font=BOLD[36], fill=CREAM)


def footer(draw: ImageDraw.ImageDraw, caption: str) -> None:
    draw.line((54, 489, 906, 489), fill=(76, 104, 72), width=1)
    draw.text((54, 501), caption, font=FONTS[14], fill=MUTED)


def render_system(time: float) -> Image.Image:
    image, draw = canvas()
    header(draw, "PEHELWAN / AUTONOMY CONCEPT", "Intelligence connected to action.")
    cards = [
        ((55, 188, 307, 282), "PERCEPTION & AI", "IN DEVELOPMENT"),
        ((653, 188, 905, 282), "NAVIGATION", "IN DEVELOPMENT"),
        ((55, 340, 307, 434), "OPERATOR CONTROL", "CONTROL CONCEPT"),
        ((653, 340, 905, 434), "TASK HARDWARE", "DOMAIN-SPECIFIC"),
    ]
    anchors = [(307, 235), (653, 235), (307, 387), (653, 387)]
    center = (480, 311)
    active = min(3, int(time / (DURATION / 4)))
    phase = (time % (DURATION / 4)) / (DURATION / 4)

    for index, anchor in enumerate(anchors):
        draw.line((*center, *anchor), fill=(67, 94, 67), width=2)
        if index == active:
            progress = ease(phase)
            point = (center[0] + (anchor[0] - center[0]) * progress,
                     center[1] + (anchor[1] - center[1]) * progress)
            draw.line((*center, *point), fill=LIME, width=3)
            draw.ellipse((point[0] - 6, point[1] - 6, point[0] + 6, point[1] + 6), fill=LIME)

    for index, (box, title, status) in enumerate(cards):
        selected = index == active
        draw.rounded_rectangle(box, radius=4, fill=PANEL, outline=LIME if selected else (84, 105, 80), width=2 if selected else 1)
        draw.text((box[0] + 16, box[1] + 21), title, font=BOLD[18], fill=CREAM)
        draw.text((box[0] + 16, box[1] + 57), status, font=FONTS[14], fill=LIME if selected else MUTED)

    pulse = 2 * math.sin(time * math.pi * 2 / DURATION)
    core = (375 - pulse, 247 - pulse, 585 + pulse, 375 + pulse)
    draw.rounded_rectangle(core, radius=6, fill=(31, 55, 35), outline=LIME, width=2)
    label = "AI / AUTONOMY CONCEPT"
    label_width = draw.textbbox((0, 0), label, font=FONTS[14])[2]
    draw.text((480 - label_width / 2, 270), label, font=FONTS[14], fill=MUTED)
    draw.text((407, 295), "PEHELWAN", font=BOLD[28], fill=CREAM)
    draw.line((413, 342, 548, 342), fill=LIME, width=2)
    footer(draw, "CONCEPT ANIMATION  /  AUTONOMOUS OPERATION IN DEVELOPMENT")
    return image


def render_vision(time: float) -> Image.Image:
    image, draw = canvas()
    header(draw, "PEHELWAN / AGRICULTURE CONCEPT", "From field view to field action.")
    steps = ["NAVIGATE", "DETECT", "TARGET"]
    active = min(2, int(time / (DURATION / 3)))
    for index, step in enumerate(steps):
        x = 54 + index * 294
        draw.rounded_rectangle((x, 121, x + 273, 156), radius=3,
                               fill=(45, 72, 42) if active == index else (24, 42, 29),
                               outline=LIME if active == index else (77, 100, 74), width=1)
        draw.text((x + 15, 129), step, font=BOLD[16], fill=LIME if active == index else MUTED)

    field = (54, 176, 906, 473)
    draw.rounded_rectangle(field, radius=5, fill=(25, 44, 29), outline=(72, 105, 71), width=1)
    for x in (178, 322, 638, 782):
        draw.line((x, 193, x, 456), fill=(77, 111, 63), width=2)
        for y in range(218, 451, 42):
            draw.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(104, 151, 68))
            draw.line((x - 12, y, x + 12, y), fill=(126, 172, 84), width=2)

    # The machine moves between rows. Overlays are schematic, not model output.
    travel = ease(min(1.0, time / 5.5))
    machine_y = 414 - 181 * travel
    draw.line((480, 196, 480, 445), fill=(63, 91, 61), width=2)
    draw.line((480, machine_y, 480, 445), fill=LIME, width=3)

    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    translucent = ImageDraw.Draw(overlay)
    scan_top = max(190, machine_y - 115)
    translucent.polygon([(480, machine_y - 18), (389, scan_top), (571, scan_top)],
                        fill=(216, 239, 101, 26), outline=(216, 239, 101, 100))
    image = Image.alpha_composite(image.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((447, machine_y - 24, 513, machine_y + 29), radius=9,
                           fill=(212, 220, 193), outline=LIME, width=2)
    draw.rectangle((461, machine_y - 13, 499, machine_y + 10), fill=(32, 58, 37))
    for x in (445, 515):
        draw.ellipse((x - 7, machine_y - 18, x + 7, machine_y - 4), fill=(14, 20, 15))
        draw.ellipse((x - 7, machine_y + 10, x + 7, machine_y + 24), fill=(14, 20, 15))

    if time > 2.1:
        scan = ease((time - 2.1) / 1.1)
        ring = 12 + 9 * scan
        for x, y in ((322, 260), (638, 302), (322, 386)):
            draw.ellipse((x - ring, y - ring, x + ring, y + ring), outline=LIME, width=2)

    if time > 4.5:
        target = (638, 302)
        draw.ellipse((target[0] - 25, target[1] - 25, target[0] + 25, target[1] + 25), outline=ORANGE, width=3)
        draw.line((480, machine_y, *target), fill=ORANGE, width=2)
        draw.rectangle((665, 284, 800, 310), fill=(25, 44, 29))
        draw.text((672, 290), "TARGETED TOOL", font=BOLD[14], fill=ORANGE)

    draw.text((74, 437), "ILLUSTRATIVE VISION WORKFLOW", font=BOLD[14], fill=CREAM)
    footer(draw, "AGRICULTURAL CONCEPT  /  NOT RECORDED FIELD PERFORMANCE")
    return image.convert("RGB")


def encode(name: str, render) -> None:
    ASSETS.mkdir(exist_ok=True)
    path = ASSETS / f"{name}.webm"
    poster = ASSETS / f"{name}-poster.webp"
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"VP80"), FPS, (WIDTH, HEIGHT))
    if not writer.isOpened():
        raise RuntimeError("OpenCV could not open a VP8 WebM encoder")
    poster_index = int(3.4 * FPS)
    try:
        for index in range(FPS * DURATION):
            frame = render(index / FPS)
            if index == poster_index:
                frame.save(poster, "WEBP", quality=85, method=6)
            writer.write(cv2.cvtColor(np.asarray(frame), cv2.COLOR_RGB2BGR))
    finally:
        writer.release()

    capture = cv2.VideoCapture(str(path))
    frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    readable, _ = capture.read()
    capture.release()
    if not readable or frame_count != FPS * DURATION:
        raise RuntimeError(f"Encoded video verification failed: {path}")
    print(f"{path.name}: {frame_count} frames, {path.stat().st_size} bytes")
    print(f"{poster.name}: {poster.stat().st_size} bytes")


if __name__ == "__main__":
    encode("pehelwan-system-concept", render_system)
    encode("pehelwan-vision-concept", render_vision)
