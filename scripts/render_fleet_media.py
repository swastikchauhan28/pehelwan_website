"""Compose a realistic fleet concept from local generated artwork.

All routes, detections and fleet states are authored animation data, not real
perception, planning, telemetry or machine control. Source PNGs are unchanged.
The original field's baked-in crate is retouched once before a tree is added.
Run from the project root: python scripts/render_fleet_media.py
"""
from __future__ import annotations

import math
import subprocess
import sys
import time
from functools import lru_cache
from pathlib import Path
from uuid import uuid4

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1280, 720
FPS, DURATION = 20, 24
NAME = "pehelwan-fleet-tree-utility-refined-concept"
CREAM = (247, 248, 237)
LIME = (213, 240, 115)
CYAN = (129, 221, 227)
ORANGE = (255, 190, 96)
MUTED = (194, 210, 192)
NIGHT = (10, 20, 16)
MAIN_Y, DETOUR_Y = 382.0, 444.0
# Authored pixel bounds in the 1280x720 composition; these are not world units.
OBSTACLE = (659.0, 349.0, 717.0, 409.0)
VEHICLE_WIDTH = 118
TREE_WIDTH = 58
TREE_CENTER = (688, 379)
STORY_TIMES = (2.5, 6.6, 8.8, 11.7, 14.2, 16.5, 20.3, 23.5)


def font(size, bold=False):
    for name in (["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]):
        path = Path("C:/Windows/Fonts") / name
        if path.exists():
            return ImageFont.truetype(path, size)
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)


F = {size: font(size) for size in (15, 16, 17, 18, 20, 24)}
B = {size: font(size, True) for size in (15, 16, 17, 18, 20, 24)}


def ease(value):
    v = max(0.0, min(1.0, value))
    return v * v * (3 - 2 * v)


def smoother(value):
    v = max(0.0, min(1.0, value))
    return v * v * v * (v * (v * 6 - 15) + 10)


@lru_cache(maxsize=1)
def artwork():
    with Image.open(ROOT / "assets/fleet-field-aerial.png") as source:
        field = source.convert("RGB").resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    # The prior crate and its shadow are part of the photograph. Blend a clear
    # patch from the same lane over that bounded area; crop rows remain fixed.
    soil = np.asarray(field).copy()
    clear_soil = soil[320:440, 770:890].copy()
    mask = np.zeros((120, 120), dtype=np.uint8)
    cv2.ellipse(mask, (60, 60), (57, 57), 0, 0, 360, 255, -1)
    field = Image.fromarray(cv2.seamlessClone(clear_soil, soil, mask, TREE_CENTER, cv2.NORMAL_CLONE)).convert("RGBA")
    with Image.open(ROOT / "assets/fleet-tree-overhead.png") as source:
        tree = source.convert("RGBA")
        bounds = tree.getchannel("A").point(lambda p: 255 if p > 128 else 0).getbbox()
        assert bounds is not None, "tree asset has no visible pixels"
        tree = tree.crop(bounds)
        tree = tree.resize((TREE_WIDTH, round(tree.height * TREE_WIDTH / tree.width)), Image.Resampling.LANCZOS)
    assert tree.width <= OBSTACLE[2] - OBSTACLE[0] and tree.height <= OBSTACLE[3] - OBSTACLE[1]
    tree_x, tree_y = round(TREE_CENTER[0] - tree.width/2), round(TREE_CENTER[1] - tree.height/2)
    shadow = Image.new("RGBA", tree.size, (23, 33, 19, 0))
    shadow.putalpha(tree.getchannel("A").filter(ImageFilter.GaussianBlur(4)).point(lambda p: round(p * .45)))
    field.alpha_composite(shadow, (tree_x + 6, tree_y + 6))
    field.alpha_composite(tree, (tree_x, tree_y))
    with Image.open(ROOT / "assets/pehelwan-overhead-red-green-utility.png") as source:
        vehicle = source.convert("RGBA")
        # Faint alpha specks must not distort the visible vehicle's render scale.
        bounds = vehicle.getchannel("A").point(lambda p: 255 if p > 128 else 0).getbbox()
        assert bounds is not None, "vehicle asset has no visible pixels"
        vehicle = vehicle.crop(bounds)
        vehicle = vehicle.resize((VEHICLE_WIDTH, round(vehicle.height * VEHICLE_WIDTH / vehicle.width)),
                                 Image.Resampling.LANCZOS)
    return field, vehicle


def route_y(x):
    if x < 350:
        return MAIN_Y
    if x < 620:
        return MAIN_Y + (DETOUR_Y - MAIN_Y) * smoother((x - 350) / 270)
    if x < 790:
        return DETOUR_Y
    if x < 1090:
        return DETOUR_Y - (DETOUR_Y - MAIN_Y) * smoother((x - 790) / 300)
    return MAIN_Y


def primary_pose(t):
    # Decelerate into a planning pause, restart smoothly, follow the curve tangent.
    if t < 6:
        x = 155 + (195 / 6.625) * t
    elif t < 7.25:
        u = (t - 6) / 1.25
        x = 155 + (195 / 6.625) * 6 + (195 / 6.625) * .625 * (2 * u - u * u)
    elif t < 10:
        x = 350.0
    else:
        u = t - 10
        speed = 830 / 13.5
        x = 350 + (speed * u * u / 2 if u < 1 else speed * (u - .5))
    y = route_y(x) if t >= 10 else MAIN_Y
    slope = (route_y(x + .1) - route_y(x - .1)) / .2 if t >= 10 else 0
    return x, y, math.atan(slope)


def all_poses(t):
    return [("A01", *primary_pose(t), LIME),
            ("A02", 270 + 31 * t, 141.0, 0.0, CYAN),
            ("A03", 1080 - 29 * t, 605.0, math.pi, ORANGE)]


def phase(t):
    if t < 6:
        return 0, "Three machines. One connected fleet.", "A01, A02 and A03 follow their assigned working lanes."
    if t < 8:
        return 1, "Obstacle detected ahead.", "A01 slows and pauses as an object blocks its route."
    if t < 10:
        return 2, "A new path around the obstacle.", "The illustrated planner creates an available detour."
    if t < 22.6:
        return 3, "Automatic steering. Continuous fleet work.", "A01 follows the revised path; A02 and A03 continue."
    return 4, "Clear of the obstacle. Mission continues.", "A01 rejoins its working lane and continues the mission."


def panel(draw, box, radius=10, fill=(8, 18, 14, 218), outline=(214, 235, 211, 70)):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=1)


def dashed(draw, a, b, color, width=2, dash=12, gap=10):
    distance = math.dist(a, b)
    for step in np.arange(0, distance, dash + gap):
        s, e = step / distance, min(step + dash, distance) / distance
        draw.line((a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s,
                   a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e), fill=color, width=width)


def route_overlay(t):
    layer = Image.new("RGBA", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(layer)
    dashed(draw, (90, 141), (1190, 141), (*CYAN, 120), 2, 10, 12)
    dashed(draw, (90, 605), (1190, 605), (*ORANGE, 115), 2, 10, 12)
    dashed(draw, (90, MAIN_Y), (1190, MAIN_Y), (255, 255, 241, 165), 3, 14, 10)
    if t >= 8:
        end = 350 + 840 * ease((t - 8) / 1.7)
        path = [(x, route_y(x)) for x in np.arange(350, end + 1, 2)]
        if len(path) > 1:
            draw.line(path, fill=(14, 27, 12, 130), width=11, joint="curve")
            draw.line(path, fill=(*LIME, 245), width=4, joint="curve")
    if 5.8 <= t < 22.6:
        x1, y1, x2, y2 = OBSTACLE
        pulse = 2 * math.sin(t * 5)
        draw.rounded_rectangle((x1-7-pulse, y1-7-pulse, x2+7+pulse, y2+2+pulse),
                               radius=5, outline=(*ORANGE, 235), width=2)
        for x,y,dx,dy in ((x1-5,y1-5,1,1),(x2+5,y1-5,-1,1),(x1-5,y2+2,1,-1),(x2+5,y2+2,-1,-1)):
            draw.line((x,y,x+13*dx,y), fill=(*ORANGE,255), width=4)
            draw.line((x,y,x,y+13*dy), fill=(*ORANGE,255), width=4)
        panel(draw, (628, 306, 754, 335), radius=5, outline=(*ORANGE, 180))
        draw.text((639, 311), "OBJECT: TREE", font=B[15], fill=(*ORANGE, 255))
    # This restrained fan illustrates perception; it is not measured sensor data.
    if 3.7 < t < 8:
        fan = Image.new("RGBA", (WIDTH, HEIGHT))
        scan = ImageDraw.Draw(fan)
        x, y, _ = primary_pose(t)
        reach = 370
        scan.polygon(((x+48,y),(x+reach,y-70),(x+reach,y+70)), fill=(*CYAN,25))
        sx = x + 60 + ((t * .7) % 1) * (reach - 60)
        half = (sx - x - 48) * 70 / (reach - 48)
        scan.line((sx,y-half,sx,y+half), fill=(*CYAN,145), width=2)
        # Detection labels remain on top of the translucent scan graphic.
        fan.alpha_composite(layer)
        return fan
    return layer


@lru_cache(maxsize=500)
def rotated_vehicle(angle_degrees):
    sprite = artwork()[1].rotate(-angle_degrees, resample=Image.Resampling.BICUBIC, expand=True)
    shadow = Image.new("RGBA", (sprite.width+16, sprite.height+16))
    mask = Image.new("L", shadow.size)
    mask.paste(sprite.getchannel("A"), (8, 8))
    shadow.putalpha(mask.filter(ImageFilter.GaussianBlur(3)).point(lambda p: int(p * .42)))
    return sprite, shadow


def draw_vehicle(image, name, x, y, heading, color, t):
    sprite, shadow = rotated_vehicle(round(math.degrees(heading), 1))
    image.alpha_composite(shadow, (round(x-shadow.width/2-3), round(y-shadow.height/2+5)))
    if name != "A01" or t < 7.2 or t > 10.1:
        # Deterministic low-opacity dust adds motion texture, not terrain physics.
        dust = Image.new("RGBA", (WIDTH, HEIGHT))
        dd = ImageDraw.Draw(dust)
        for i in range(8):
            age = (t * 1.4 + i / 8) % 1
            distance, jitter = 44 + 39 * age, math.sin(i * 3.1) * 13
            dx = x - math.cos(heading)*distance - math.sin(heading)*jitter
            dy = y - math.sin(heading)*distance + math.cos(heading)*jitter
            r = 3 + age * 8
            dd.ellipse((dx-r,dy-r,dx+r,dy+r), fill=(194,163,112,round(27*(1-age))))
        image.alpha_composite(dust.filter(ImageFilter.GaussianBlur(3)))
    image.alpha_composite(sprite, (round(x-sprite.width/2), round(y-sprite.height/2)))
    draw = ImageDraw.Draw(image)
    label_y = y - 57 if name == "A02" else y + 36
    panel(draw, (x-29,label_y,x+29,label_y+25), radius=5)
    draw.ellipse((x-21,label_y+9,x-15,label_y+15), fill=(*color,255))
    draw.text((x-9,label_y+2), name, font=B[15], fill=(*color,255))


def interface(t):
    layer = Image.new("RGBA", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(layer)
    panel(draw, (22,18,1258,69), radius=11, fill=(7,17,13,232))
    draw.text((40,32), "PEHELWAN", font=B[20], fill=(*CREAM,255))
    draw.line((167,32,167,55), fill=(*MUTED,110))
    draw.text((183,34), "FLEET AUTONOMY", font=F[17], fill=(*MUTED,255))
    draw.text((779,34), "03 MACHINES", font=B[16], fill=(*LIME,255))
    panel(draw, (963,28,1245,59), radius=15, outline=(*ORANGE,140), fill=(33,32,20,235))
    draw.text((981,33), "CONCEPT SIMULATION", font=B[17], fill=(*ORANGE,255))
    current, title, description = phase(t)
    panel(draw, (28,202,648,278), fill=(7,17,13,218))
    draw.text((45,213), title, font=B[24], fill=(*CREAM,255))
    draw.text((45,246), description, font=F[16], fill=(*MUTED,255))
    statuses = ("ON ROUTE","DETECTING","REPLANNING","FOLLOWING DETOUR","ON ROUTE")
    panel(draw, (806,210,1252,268), fill=(7,17,13,215))
    draw.text((823,220), "A01", font=B[16], fill=(*LIME,255))
    draw.text((866,220), statuses[current], font=B[16], fill=(*CREAM,255))
    draw.text((823,244), "A02  ACTIVE       A03  ACTIVE", font=F[15], fill=(*MUTED,255))
    # The timeline is above the lower lane, clear of native video controls.
    panel(draw, (28,515,1252,552), radius=8, fill=(7,17,13,220))
    labels = ("01  COORDINATE","02  DETECT","03  REPLAN","04  FOLLOW","05  CONTINUE")
    for i, (text,x) in enumerate(zip(labels,(43,238,420,606,792))):
        draw.text((x,525), text, font=B[15], fill=(*LIME,255) if current == i else (*MUTED,180))
    draw.text((1010,525), "SAMPLE FLEET DATA", font=B[15], fill=(*ORANGE,255))
    return layer


def render(t):
    image = artwork()[0].copy()
    image.alpha_composite(route_overlay(t))
    for pose in all_poses(t):
        draw_vehicle(image, *pose, t)
    # A short end/start dip makes the existing video loop less abrupt. The
    # persistent simulation/status overlay stays visible during that transition.
    fade = min(1.0, t / .3, (DURATION - t) / .3)
    if fade < 1:
        image = Image.blend(Image.new("RGBA", image.size, (*NIGHT,255)), image, max(0,fade))
    image.alpha_composite(interface(t))
    return image.convert("RGB")


def footprint(x, y, heading):
    half_length, half_width = artwork()[1].width/2, artwork()[1].height/2
    cs, sn = math.cos(heading), math.sin(heading)
    return np.array([(x+a*cs-b*sn, y+a*sn+b*cs)
                     for a,b in ((-half_length,-half_width),(half_length,-half_width),
                                 (half_length,half_width),(-half_length,half_width))], dtype=np.float32)


def verify_geometry():
    # Validate the rotated rectangle, not just its center. A 5px artwork margin
    # has no relation to a physical machine's required obstacle clearance.
    x1,y1,x2,y2 = OBSTACLE
    margin = 5
    blocked = np.array(((x1-margin,y1-margin),(x2+margin,y1-margin),
                        (x2+margin,y2+margin),(x1-margin,y2+margin)), dtype=np.float32)
    for t in np.linspace(0,DURATION,DURATION*100+1):
        for name,x,y,heading,_ in all_poses(float(t)):
            body = footprint(x,y,heading)
            assert np.all(body[:,0]>0) and np.all(body[:,0]<WIDTH), f"{name} leaves scene at {t}"
            assert np.all(body[:,1]>70) and np.all(body[:,1]<655), f"{name} hidden by chrome at {t}"
            if name == "A01":
                area, _ = cv2.intersectConvexConvex(body,blocked)
                assert area < .01, f"Authored footprint overlaps obstacle at {t}: {area}"
    assert primary_pose(24)[0] > 1090 and primary_pose(24)[1] == MAIN_Y, "route does not rejoin"
    print("Geometry: 2,401 timeline samples; 3 machines in scene; A01 clears obstacle + 5px and rejoins")


def render_stills(poster):
    render(15.7).save(poster,"WEBP",quality=92,method=6)
    storyboard = Image.new("RGB",(1280,1440),NIGHT)
    for index,time in enumerate(STORY_TIMES):
        frame = render(time).resize((640,360),Image.Resampling.LANCZOS)
        storyboard.paste(frame,((index%2)*640,(index//2)*360))
    storyboard.save(ROOT/"docs"/"review-fleet-tree-utility-storyboard.png")
    print(f"{NAME}-poster.webp: {poster.stat().st_size} bytes; eight-frame storyboard saved")


def staged_paths(nonce):
    if len(nonce) != 32 or any(char not in "0123456789abcdef" for char in nonce):
        raise ValueError("Invalid render nonce")
    staged_output = ROOT / "assets" / f"{NAME}-{nonce}.webm"
    staged_poster = ROOT / "assets" / f"{NAME}-poster-{nonce}.webp"
    return staged_output, staged_poster


def render_worker(nonce):
    staged_output, staged_poster = staged_paths(nonce)
    render_stills(staged_poster)
    writer = cv2.VideoWriter(str(staged_output),cv2.VideoWriter_fourcc(*"VP80"),FPS,(WIDTH,HEIGHT))
    if not writer.isOpened():
        raise RuntimeError("VP8 encoder unavailable")
    try:
        for index in range(FPS*DURATION):
            frame = render(index/FPS)
            writer.write(cv2.cvtColor(np.asarray(frame),cv2.COLOR_RGB2BGR))
    finally:
        writer.release()
    capture = cv2.VideoCapture(str(staged_output))
    assert capture.isOpened(), "encoded video cannot be opened"
    assert abs(capture.get(cv2.CAP_PROP_FPS)-FPS) < .01
    count = 0
    decoded_storyboard = Image.new("RGB", (1280,1440), NIGHT)
    story_indices = {round(t*FPS): i for i,t in enumerate(STORY_TIMES)}
    try:
        while True:
            okay, frame = capture.read()
            if not okay:
                break
            assert frame.shape[:2] == (HEIGHT,WIDTH)
            if count in story_indices:
                i = story_indices[count]
                still = Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)).resize((640,360),Image.Resampling.LANCZOS)
                decoded_storyboard.paste(still,((i%2)*640,(i//2)*360))
            count += 1
    finally:
        capture.release()
    assert count == FPS*DURATION, f"Expected {FPS*DURATION} frames, decoded {count}"
    # Final review evidence shows the encoded video, not only source renders.
    decoded_storyboard.save(ROOT/"docs"/"review-fleet-tree-utility-storyboard.png")
    with Image.open(staged_poster) as check:
        check.verify()
    print(f"Validated staged film: {WIDTH}x{HEIGHT}, {FPS} fps, {count} frames, {DURATION}s", flush=True)


def main():
    verify_geometry()
    output = ROOT / "assets" / f"{NAME}.webm"
    poster = ROOT / "assets" / f"{NAME}-poster.webp"
    nonce = uuid4().hex
    staged_output, staged_poster = staged_paths(nonce)
    try:
        # Keep encoder/decoder handles in a child process so Windows can close
        # them before the validated pair replaces an older local render.
        subprocess.run([sys.executable, str(Path(__file__).resolve()), "--worker", nonce], check=True)
    except Exception:
        staged_output.unlink(missing_ok=True)
        staged_poster.unlink(missing_ok=True)
        raise
    for attempt in range(12):
        try:
            staged_output.replace(output)
            break
        except PermissionError as exc:
            if attempt == 11:
                raise RuntimeError(f"Close local previews; validated media retained at {staged_output} and {staged_poster}") from exc
            time.sleep(.5)
    staged_poster.replace(poster)
    print(f"{output.name}: {WIDTH}x{HEIGHT}, {FPS} fps, {FPS*DURATION} frames, {DURATION}s, {output.stat().st_size} bytes")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        render_worker(sys.argv[2])
    elif len(sys.argv) == 1:
        main()
    else:
        raise SystemExit("Usage: python scripts/render_fleet_media.py")
