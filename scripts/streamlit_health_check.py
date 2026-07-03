from __future__ import annotations

import os
import socket
import subprocess  # nosec B404
import sys
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


def port_is_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        return sock.connect_ex(("127.0.0.1", port)) != 0


def wait_for_http_200(port: int, timeout_seconds: int = 25) -> bool:
    deadline = time.time() + timeout_seconds
    url = f"http://127.0.0.1:{port}"
    while time.time() < deadline:
        try:
            with urlopen(url, timeout=3) as response:  # nosec B310
                if response.status == 200:
                    return True
        except (URLError, TimeoutError, OSError):
            time.sleep(1)
    return False


def start_streamlit(port: int) -> subprocess.Popen[str]:
    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "app.py",
        "--server.headless=true",
        "--server.address=127.0.0.1",
        f"--server.port={port}",
    ]
    env = os.environ.copy()
    existing_pythonpath = env.get("PYTHONPATH")
    env["PYTHONPATH"] = (
        f"{SRC}{os.pathsep}{existing_pythonpath}" if existing_pythonpath else str(SRC)
    )

    return subprocess.Popen(  # nosec B603
        command,
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )


def terminate_process(process: subprocess.Popen[str]) -> None:
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=10)


def main() -> int:
    selected_port = None
    for port in (8501, 8502):
        if port_is_free(port):
            selected_port = port
            break
        print(f"Port {port} is already in use.")

    if selected_port is None:
        print("No available Streamlit health-check port found.")
        print("Manual fallback: python -m streamlit run app.py --server.port 8503")
        return 1

    print(f"Starting Streamlit on port {selected_port} ...")
    process = start_streamlit(selected_port)
    try:
        if wait_for_http_200(selected_port):
            print(f"Streamlit health check passed: http://127.0.0.1:{selected_port}")
            return 0

        print("Streamlit did not return HTTP 200 in time.")
        terminate_process(process)
        if process.stdout:
            output = process.stdout.read(2000)
            if output:
                print("Recent Streamlit output:")
                print(output)
        print("Manual fallback: python -m streamlit run app.py")
        return 1
    finally:
        terminate_process(process)


if __name__ == "__main__":
    raise SystemExit(main())
