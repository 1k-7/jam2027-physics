# Single-Command Deploy (Zero External Files Needed!)

## Option 0 — Shortest One-Liner (Straight from GitHub)
Run on any machine with Python 3 & `curl` (downloads nothing else, keeps zero repo files):

```bash
curl -fsSL https://raw.githubusercontent.com/1k-7/jam2027-physics/main/scripts/jam2027_deploy.py | python3 -
```

## Option A — Self-Contained Python Script (`jam2027_deploy.py`)
- File size: **227.1 KB** (embeds compressed **538.5 KB** portal, SHA-256 `df23696d46334187…`)
- Works offline on Windows, macOS, and Linux with **Python 3 only** — zero `pip`, zero `npm`, zero extra folders!

```bash
python3 jam2027_deploy.py
```

Extra flags:
- `python3 jam2027_deploy.py --extract-only` → writes `jam2027_portal_dist/index.html` (double-click to open!)
- `python3 jam2027_deploy.py --port 9090` → pick a custom port
- `python3 jam2027_deploy.py --self-test` → verify embedded SHA-256 checksum & exit

## Option B — Zero-File One-Liner Shell Script (`scripts/deploy_one_liner.sh`)
- File size: **222.0 KB**
- Contains the entire portal compressed right inside a single `python3 -c "..."` command — needs **zero other files**!

```bash
bash deploy_one_liner.sh
```

## Option C — Zero-Server Instant Open (Double-Click)
- Download `jam2027_physics_portal.html` and double-click it in Chrome / Safari / Edge / Firefox — 100% interactive offline!

> **Note on Remote VMs:** If you run a local server inside this remote cloud workspace, `http://127.0.0.1:8080` binds to the VM, not your personal laptop. Download `jam2027_deploy.py` (or the ZIP/HTML) and run it locally on your machine to open on your own browser.