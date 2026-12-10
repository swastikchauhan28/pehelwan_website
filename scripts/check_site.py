"""Check local page references and all generated technology videos."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

import cv2
import tinycss2
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.anchors: list[str] = []
        self.files: list[str] = []
        self.videos: list[dict[str, str | None]] = []
        self.story_chapters: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        if tag == "video":
            self.videos.append(values)
        if "data-story-chapter" in values:
            self.story_chapters.append(values["data-story-chapter"])
        for key in ("src", "poster", "href"):
            value = values.get(key)
            if not value:
                continue
            if value.startswith("#"):
                self.anchors.append(value[1:])
            elif not urlsplit(value).scheme and not value.startswith("//"):
                self.files.append(value.split("?", 1)[0])


def css_errors(nodes: list) -> list:
    errors = [node for node in nodes if node.type == "error"]
    for node in nodes:
        if node.type == "at-rule" and node.content is not None:
            errors.extend(css_errors(tinycss2.parse_rule_list(node.content)))
        elif node.type == "qualified-rule" and node.content is not None:
            errors.extend(
                item for item in tinycss2.parse_declaration_list(node.content)
                if item.type == "error"
            )
    return errors


def main() -> None:
    page = Page()
    page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
    assert len(page.ids) == len(set(page.ids)), "duplicate HTML ids"
    assert all(anchor in page.ids for anchor in page.anchors), "missing section anchor"
    assert all(
        (ROOT / path.lstrip("/")).is_file() or
        (ROOT / "public" / path.lstrip("/")).is_file()
        for path in page.files
    ), "missing local file"
    assert len(page.videos) == 7, "expected hero, new domain film, three concepts, depth simulation and road test"
    assert page.story_chapters == ["01", "02", "03", "04", "05", "06"], "story chapters must follow the product journey"
    with Image.open(ROOT / "assets/pehelwan-rover-yard.png") as rover_image:
        assert rover_image.size == (1212, 1298), "wrong supplied rover image dimensions"
        rover_image.verify()
    for domain in ("municipal", "industrial", "infrastructure"):
        with Image.open(ROOT / f"assets/application-{domain}.png") as background:
            assert background.size == (1536, 1024), f"wrong application background dimensions: {domain}"
            background.verify()
    assert all("controls" not in video for video in page.videos), "video has visible playback controls"
    assert all(all(key in video for key in ("muted", "loop", "playsinline", "poster")) for video in page.videos), "automatic video lacks muted loop or poster"
    assert sum("auto-video" in (video.get("class") or "") for video in page.videos) == 6, "showcase clip is not observed for automatic playback"
    assert sum("concept-video" in (video.get("class") or "") for video in page.videos) == 3
    hero_videos = [video for video in page.videos if "hero-background-video" in (video.get("class") or "")]
    assert len(hero_videos) == 1 and all(key in hero_videos[0] for key in ("autoplay", "muted", "loop", "playsinline", "poster"))

    css = tinycss2.parse_stylesheet((ROOT / "styles.css").read_text(encoding="utf-8"))
    assert not css_errors(css), "CSS parse error"

    media_specs = (
        ("pehelwan-system-concept", 960, 540, 140),
        ("pehelwan-vision-concept", 960, 540, 140),
        ("pehelwan-fleet-tree-utility-refined-concept", 1280, 720, 480),
        ("pehelwan-depth-navigation-simulation-145647", 840, 380, 1382),
    )
    for name, width, height, expected_frames in media_specs:
        with Image.open(ROOT / f"assets/{name}-poster.webp") as poster:
            assert poster.size == (width, height), f"wrong poster size: {name}"
            poster.verify()
        capture = cv2.VideoCapture(str(ROOT / f"assets/{name}.webm"))
        assert capture.isOpened(), f"cannot open {name}"
        assert abs(capture.get(cv2.CAP_PROP_FPS) - 20) < 0.01, f"wrong frame rate: {name}"
        frames = 0
        while True:
            readable, frame = capture.read()
            if not readable:
                break
            assert frame.shape[:2] == (height, width), f"wrong frame size: {name}"
            frames += 1
        capture.release()
        assert frames == expected_frames, f"{name} decoded {frames} frames, expected {expected_frames}"
        print(f"{name}: {frames} decodable frames; poster valid")

    with Image.open(ROOT / "assets/pehelwan-cinematic-background-poster.webp") as poster:
        assert poster.size == (1344, 768), "wrong hero poster size"
        poster.verify()
    capture = cv2.VideoCapture(str(ROOT / "assets/pehelwan-cinematic-background.mp4"))
    assert capture.isOpened(), "cannot open hero background"
    assert abs(capture.get(cv2.CAP_PROP_FPS) - 24) < 0.01, "wrong hero frame rate"
    frames = 0
    while True:
        readable, frame = capture.read()
        if not readable:
            break
        assert frame.shape[:2] == (768, 1344), "wrong hero frame size"
        frames += 1
    capture.release()
    assert frames == 243, f"hero decoded {frames} frames, expected 243"
    print(f"hero background: {frames} decodable frames; poster valid")

    with Image.open(ROOT / "assets/defence-logistics-cinematic-concept-poster.webp") as poster:
        assert poster.size == (1344, 768), "wrong domain-film poster size"
        poster.verify()
    capture = cv2.VideoCapture(str(ROOT / "assets/defence-logistics-cinematic-concept.mp4"))
    assert capture.isOpened(), "cannot open domain film"
    assert abs(capture.get(cv2.CAP_PROP_FPS) - 24) < 0.01, "wrong domain-film frame rate"
    frames = 0
    while True:
        readable, frame = capture.read()
        if not readable:
            break
        assert frame.shape[:2] == (768, 1344), "wrong domain-film frame size"
        frames += 1
    capture.release()
    assert frames == 243, f"domain film decoded {frames} frames, expected 243"
    print(f"domain film: {frames} decodable frames; poster valid")

    print(f"Page: {len(page.ids)} unique IDs, {len(page.files)} local references, CSS valid")


if __name__ == "__main__":
    main()
