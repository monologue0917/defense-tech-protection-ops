"""Capture Streamlit UI screenshots with local Chrome DevTools Protocol.

This script is intentionally Python-only. It does not require Node, npm,
Playwright, Docker, or any production security tooling.
"""

from __future__ import annotations

import base64
import json
import shutil

# Fixed local Streamlit and browser commands only.
import subprocess  # nosec B404
import sys
import tempfile
import time
from pathlib import Path
from urllib.error import URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

import websocket

ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS_DIR = ROOT / "screenshots"
STREAMLIT_URL = "http://127.0.0.1:8501"
CDP_PORT = 9233
VIEWPORT = {"width": 1440, "height": 1200, "deviceScaleFactor": 1, "mobile": False}

ROUTES = [
    ("01_home.png", "/"),
    ("02_dashboard.png", "/dashboard"),
    ("03_media_inventory.png", "/media_inventory"),
    ("04_export_approval.png", "/export_approval"),
    ("05_log_review.png", "/log_review"),
    ("06_monthly_report.png", "/monthly_report"),
    ("07_laptop_export_check.png", "/laptop_export_check"),
    ("08_control_evidence_matrix.png", "/control_evidence_matrix"),
]

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
]


class CdpClient:
    """Tiny Chrome DevTools Protocol client for screenshot capture."""

    def __init__(self, websocket_url: str) -> None:
        self.ws = websocket.create_connection(websocket_url, timeout=5)
        self._counter = 0

    def close(self) -> None:
        self.ws.close()

    def send(self, method: str, params: dict[str, object] | None = None) -> dict[str, object]:
        self._counter += 1
        message_id = self._counter
        self.ws.send(json.dumps({"id": message_id, "method": method, "params": params or {}}))

        while True:
            message = json.loads(self.ws.recv())
            if message.get("id") == message_id:
                if "error" in message:
                    raise RuntimeError(message["error"])
                return message.get("result", {})


def request_json(url: str, method: str = "GET") -> dict[str, object]:
    request = Request(url, method=method)
    # Fixed local CDP endpoint only.
    with urlopen(request, timeout=5) as response:  # nosec B310
        return json.loads(response.read().decode("utf-8"))


def is_streamlit_ready() -> bool:
    try:
        # Fixed localhost URL only.
        with urlopen(STREAMLIT_URL, timeout=3) as response:  # nosec B310
            return response.status == 200
    except URLError:
        return False


def start_streamlit_if_needed() -> subprocess.Popen[str] | None:
    if is_streamlit_ready():
        return None

    # Command uses sys.executable and fixed arguments.
    process = subprocess.Popen(  # nosec B603
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--server.port",
            "8501",
            "--server.headless",
            "true",
        ],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        text=True,
    )

    deadline = time.time() + 20
    while time.time() < deadline:
        if is_streamlit_ready():
            return process
        time.sleep(0.5)

    process.terminate()
    raise RuntimeError("Streamlit server did not become ready on port 8501.")


def find_browser() -> Path:
    for candidate in CHROME_CANDIDATES:
        if candidate.exists():
            return candidate
    raise RuntimeError(
        "Chrome or Edge was not found. Install Chrome/Edge or capture screenshots manually."
    )


def wait_for_cdp(port: int) -> None:
    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            request_json(f"http://127.0.0.1:{port}/json/version")
            return
        except (URLError, TimeoutError):
            time.sleep(0.2)
    raise RuntimeError("Chrome DevTools Protocol did not become ready.")


def open_cdp_tab(port: int, url: str) -> CdpClient:
    target = request_json(f"http://127.0.0.1:{port}/json/new?{quote('about:blank')}", method="PUT")
    client = CdpClient(str(target["webSocketDebuggerUrl"]))
    client.send("Page.enable")
    client.send("Runtime.enable")
    client.send("Emulation.setDeviceMetricsOverride", VIEWPORT)
    client.send("Page.navigate", {"url": url})
    return client


def wait_for_streamlit_page(client: CdpClient, expected_url: str) -> None:
    deadline = time.time() + 25
    while time.time() < deadline:
        time.sleep(0.5)
        result = client.send(
            "Runtime.evaluate",
            {
                "expression": """
                (() => {
                  const widgets = document.querySelectorAll(
                    '.dtp-kpi-card,.dtp-feature-card,.dtp-stage-card,.dtp-info-panel,.dtp-detail-item,'
                    + '[data-testid="stDataFrame"],[data-testid="stTable"]'
                  ).length;
                  return { widgets, href: location.href };
                })()
                """,
                "returnByValue": True,
            },
        )
        value = result.get("result", {}).get("value", {})
        href = str(value.get("href", ""))
        widgets = int(value.get("widgets", 0))
        if href.rstrip("/") == expected_url.rstrip("/") and widgets >= 2:
            time.sleep(1.5)
            return

    raise RuntimeError(f"Streamlit page did not render in time: {expected_url}")


def capture_route(file_name: str, route: str, port: int) -> int:
    url = f"{STREAMLIT_URL}{route}"
    client = open_cdp_tab(port, url)
    try:
        wait_for_streamlit_page(client, url)
        client.send(
            "Runtime.evaluate", {"expression": "window.scrollTo(0, 0)", "returnByValue": True}
        )
        time.sleep(0.3)
        screenshot = client.send("Page.captureScreenshot", {"format": "png", "fromSurface": True})
        data = base64.b64decode(str(screenshot["data"]))
        output_path = SCREENSHOTS_DIR / file_name
        output_path.write_bytes(data)
        return len(data)
    finally:
        client.close()


def main() -> int:
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    streamlit_process = start_streamlit_if_needed()
    browser = find_browser()
    profile_dir = Path(tempfile.mkdtemp(prefix="dtpoc-cdp-"))
    # Browser path is selected from fixed local candidates.
    chrome_process = subprocess.Popen(  # nosec B603
        [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--no-first-run",
            "--no-default-browser-check",
            "--remote-allow-origins=*",
            f"--user-data-dir={profile_dir}",
            f"--remote-debugging-port={CDP_PORT}",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        wait_for_cdp(CDP_PORT)
        for file_name, route in ROUTES:
            size = capture_route(file_name, route, CDP_PORT)
            print(f"captured {file_name} ({size} bytes)")
    finally:
        chrome_process.terminate()
        try:
            chrome_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            chrome_process.kill()
        shutil.rmtree(profile_dir, ignore_errors=True)

        if streamlit_process is not None:
            streamlit_process.terminate()
            try:
                streamlit_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                streamlit_process.kill()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
