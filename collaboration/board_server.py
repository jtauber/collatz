"""Serve the review board on this machine and keep it current.

Serves collaboration/ at http://127.0.0.1:8766/queue.html (this machine only) and reruns queue.py
every minute. The open page polls queue-stamp.js and reloads itself when the board has changed,
keeping its filters, search, scroll position and folded cards.

usage: python3 collaboration/board_server.py [port]"""
import http.server, subprocess, sys, threading, time
from functools import partial
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVERY = 60  # seconds between rebuilds


def rebuild() -> None:
    while True:
        run = subprocess.run([sys.executable, "-I", "-B", str(HERE / "queue.py")], cwd=HERE, capture_output=True, text=True)
        if run.returncode:
            print(f"queue.py failed at {time.strftime('%H:%M:%S')}: {run.stderr.strip()}", flush=True)
        time.sleep(EVERY)


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args) -> None:  # quiet: the page polls every 20 s
        pass


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
    threading.Thread(target=rebuild, daemon=True).start()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, directory=str(HERE)))
    print(f"Review board at http://127.0.0.1:{port}/queue.html, rebuilt every {EVERY} s", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
