# -*- coding: utf-8 -*-
"""
Generates a 100% SELF-CONTAINED single-file deployable Python launcher:
  scripts/jam2027_deploy.py

Zero external files required! It embeds the entire interactive JAM 2027 Physics
portal (zlib + base64) inside a single Python 3 stdlib script. Running:
    python3 jam2027_deploy.py
unpacks index.html into ./jam2027_portal_dist/ and serves it immediately on a
local port (default 8080, auto-falls back if busy).
Also supports:
    python3 jam2027_deploy.py --extract-only   (writes ./jam2027_portal_dist/index.html)
    python3 jam2027_deploy.py --self-test      (extracts to temp dir, checks SHA-256, exits 0)
    python3 jam2027_deploy.py --port 9000      (custom port)

Also emits scripts/deploy_one_liner.sh showing the single copy-pasteable shell
command that recreates and launches the portal anywhere with Python 3.
"""
import base64
import hashlib
import zlib
from pathlib import Path

BASE = Path("/home/antigravity/jam2027-physics")
ARTIFACT = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/1e9d1799-6753-4c24-b0a8-abd74ecf017d/jam2027_physics_portal.html")
OUT_PY = BASE / "scripts" / "jam2027_deploy.py"
OUT_SH = BASE / "scripts" / "deploy_one_liner.sh"
OUT_CMD = BASE / "exports" / "SINGLE_COMMAND_DEPLOY.md"


def build_deployer():
    raw = ARTIFACT.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    comp = zlib.compress(raw, level=9)
    b64 = base64.b64encode(comp).decode("ascii")
    # Wrap lines to 100 chars for clean readability/diffs
    wrapped = "\n".join(b64[i:i + 100] for i in range(0, len(b64), 100))

    launcher = f'''#!/usr/bin/env python3
"""
IIT JAM 2027 Physics (PH) — Single-Command Self-Contained Deployable Portal
NO external files, NO pip installs, NO node/npm needed — pure Python 3 stdlib!

Usage:
  python3 jam2027_deploy.py                 # Unpack & serve on http://127.0.0.1:8080
  python3 jam2027_deploy.py --port 9090     # Serve on custom port
  python3 jam2027_deploy.py --extract-only  # Only write jam2027_portal_dist/index.html
  python3 jam2027_deploy.py --self-test     # Verify embedded payload integrity & exit
"""
import argparse
import base64
import functools
import hashlib
import http.server
import socket
import tempfile
import zlib
from pathlib import Path

EXPECTED_SHA256 = "{sha}"
RAW_SIZE_BYTES = {len(raw)}

PAYLOAD_B64 = """
{wrapped}
"""


def decode_portal() -> bytes:
    compressed = base64.b64decode("".join(PAYLOAD_B64.split()))
    data = zlib.decompress(compressed)
    got = hashlib.sha256(data).hexdigest()
    if got != EXPECTED_SHA256:
        raise RuntimeError(f"Checksum mismatch! expected={{EXPECTED_SHA256}}, got={{got}}")
    return data


def find_free_port(preferred: int) -> int:
    for port in [preferred] + list(range(preferred + 1, preferred + 50)):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main():
    parser = argparse.ArgumentParser(description="Self-contained IIT JAM 2027 Physics Portal deployer")
    parser.add_argument("--port", type=int, default=8080, help="Port to serve on (default: 8080)")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--out-dir", default="jam2027_portal_dist", help="Output folder for extracted HTML")
    parser.add_argument("--extract-only", action="store_true", help="Extract index.html without starting server")
    parser.add_argument("--self-test", action="store_true", help="Verify embedded payload & exit 0")
    args = parser.parse_args()

    data = decode_portal()
    if args.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "index.html"
            p.write_bytes(data)
            assert p.stat().st_size == RAW_SIZE_BYTES
        print(f"SELF-TEST OK: decoded {{len(data):,}} bytes, sha256={{EXPECTED_SHA256[:16]}}...")
        return

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    index_file = out_dir / "index.html"
    index_file.write_bytes(data)
    print(f"Extracted standalone portal ({{len(data)/1024:.1f}} KB) -> {{index_file}}")

    if args.extract_only:
        return

    port = find_free_port(args.port) if args.host in ("127.0.0.1", "localhost") else args.port
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out_dir))
    with http.server.ThreadingHTTPServer((args.host, port), handler) as httpd:
        url = f"http://{{args.host}}:{{port}}/"
        print(f"Serving IIT JAM 2027 Physics Portal at {{url}}  (Ctrl+C to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\\nStopped cleanly.")


if __name__ == "__main__":
    main()
'''
    OUT_PY.write_text(launcher, encoding="utf-8")
    OUT_PY.chmod(0o755)

    # Also build a single-line zero-file bash command (embeds compressed payload directly!)
    one_liner_py = (
        f"import base64,zlib,pathlib,http.server,functools;"
        f"d=pathlib.Path('jam2027_portal_dist');d.mkdir(exist_ok=True);"
        f"(d/'index.html').write_bytes(zlib.decompress(base64.b64decode('{b64}')));"
        f"print('Serving at http://127.0.0.1:8080/ (Ctrl+C to stop)');"
        f"http.server.ThreadingHTTPServer(('127.0.0.1',8080),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(d))).serve_forever()"
    )
    sh_content = "#!/usr/bin/env bash\nset -euo pipefail\n# Single-command zero-external-files deployer for IIT JAM 2027 Physics Portal\npython3 -c \"" + one_liner_py + "\"\n"
    OUT_SH.write_text(sh_content, encoding="utf-8")
    OUT_SH.chmod(0o755)

    OUT_CMD.parent.mkdir(parents=True, exist_ok=True)
    doc = "\n".join([
        "# Single-Command Deploy (Zero External Files Needed!)",
        "",
        "## Option A — Self-Contained Python Script (`jam2027_deploy.py`)",
        f"- File size: **{OUT_PY.stat().st_size / 1024:.1f} KB** (embeds compressed **{len(raw) / 1024:.1f} KB** portal, SHA-256 `{sha[:16]}…`)",
        "- Works offline on Windows, macOS, and Linux with **Python 3 only** — zero `pip`, zero `npm`, zero extra folders!",
        "",
        "```bash",
        "python3 jam2027_deploy.py",
        "```",
        "",
        "Extra flags:",
        "- `python3 jam2027_deploy.py --extract-only` → writes `jam2027_portal_dist/index.html` (double-click to open!)",
        "- `python3 jam2027_deploy.py --port 9090` → pick a custom port",
        "- `python3 jam2027_deploy.py --self-test` → verify embedded SHA-256 checksum & exit",
        "",
        "## Option B — Zero-File One-Liner Shell Script (`scripts/deploy_one_liner.sh`)",
        f"- File size: **{OUT_SH.stat().st_size / 1024:.1f} KB**",
        "- Contains the entire portal compressed right inside a single `python3 -c \"...\"` command — needs **zero other files**!",
        "",
        "```bash",
        "bash deploy_one_liner.sh",
        "```",
        "",
        "## Option C — Zero-Server Instant Open (Double-Click)",
        "- Download `jam2027_physics_portal.html` and double-click it in Chrome / Safari / Edge / Firefox — 100% interactive offline!",
        "",
        "> **Note on Remote VMs:** If you run a local server inside this remote cloud workspace, `http://127.0.0.1:8080` binds to the VM, not your personal laptop. Download `jam2027_deploy.py` (or the ZIP/HTML) and run it locally on your machine to open on your own browser.",
    ])
    OUT_CMD.write_text(doc, encoding="utf-8")

    print(f"OK: Built standalone deployer -> {OUT_PY} ({OUT_PY.stat().st_size/1024:.1f} KB, compressed from {len(raw)/1024:.1f} KB)")
    print(f"OK: Built zero-file one-liner -> {OUT_SH} ({OUT_SH.stat().st_size/1024:.1f} KB)")
    print(f"OK: Built deploy guide        -> {OUT_CMD}")


if __name__ == "__main__":
    build_deployer()
