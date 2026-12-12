"""Check the packaged legal pages at a real 390 px CSS viewport in local Edge."""

from __future__ import annotations

import base64
import json
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.request
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import websocket


ROOT = Path(__file__).resolve().parents[1]
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args: object) -> None:
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT / "dist")))
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
profile = Path(tempfile.mkdtemp(prefix="pehelwan-legal-cdp-"))
assert profile.resolve().is_relative_to(Path(tempfile.gettempdir()).resolve())
process = None
ws = None
try:
    process = subprocess.Popen(
        [str(EDGE), "--headless=new", "--disable-gpu", "--no-first-run", "--remote-debugging-port=0", "--remote-allow-origins=*", f"--user-data-dir={profile}", "about:blank"],
        creationflags=subprocess.CREATE_NO_WINDOW,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    port_file = profile / "DevToolsActivePort"
    for _ in range(100):
        if port_file.exists():
            break
        time.sleep(.1)
    port = int(port_file.read_text().splitlines()[0])
    pages = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=5))
    page = next(item for item in pages if item["type"] == "page")
    ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=15, origin="http://localhost")
    counter = 0

    def send(method: str, params: dict | None = None) -> dict:
        global counter
        counter += 1
        request_id = counter
        ws.send(json.dumps({"id": request_id, "method": method, "params": params or {}}))
        while True:
            response = json.loads(ws.recv())
            if response.get("id") == request_id:
                if "error" in response:
                    raise RuntimeError(response["error"])
                return response.get("result", {})

    def evaluate(expression: str):
        result = send("Runtime.evaluate", {"expression": expression, "returnByValue": True})
        if "exceptionDetails" in result:
            raise RuntimeError(result["exceptionDetails"])
        return result["result"].get("value")

    send("Page.enable")
    send("Runtime.enable")
    send("Emulation.setDeviceMetricsOverride", {"width": 390, "height": 900, "deviceScaleFactor": 1, "mobile": False})
    for name in ("privacy", "terms"):
        send("Page.navigate", {"url": f"http://127.0.0.1:{server.server_port}/{name}.html"})
        for _ in range(100):
            if evaluate("document.readyState") == "complete":
                break
            time.sleep(.1)
        state = evaluate("({width:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth,heading:document.querySelector('h1')?.textContent,css:getComputedStyle(document.body).backgroundColor,links:[...document.querySelectorAll('main a')].map(a=>a.href)})")
        assert state["width"] == 390 and not state["overflow"], (name, state)
        assert state["heading"].lower() == name, (name, state)
        assert state["css"] == "rgb(11, 18, 14)", (name, state)
        screenshot = base64.b64decode(send("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": False})["data"])
        (ROOT / "docs" / f"review-legal-{name}-390.png").write_bytes(screenshot)
        print(f"PASS {name}: 390 px, no overflow, CSS loaded, {len(state['links'])} content links")
finally:
    if ws is not None:
        ws.close()
    if process is not None:
        process.terminate()
        process.wait(timeout=10)
    server.shutdown()
    server.server_close()
    shutil.rmtree(profile)
