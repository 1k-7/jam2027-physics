#!/usr/bin/env python3
"""
IIT JAM 2027 Physics — Multi-User Auth, Profile & Progress Sync Backend

Zero external dependencies (Python 3 stdlib + SQLite3 WAL).
Designed to sit strictly on 127.0.0.1:8787 behind Caddy / Nginx / Cloudflare Tunnel.

Security design:
- Random 16-digit login IDs (first digit 1-9, CSPRNG via `secrets`).
- Account IDs are NEVER stored in plaintext: stored as HMAC-SHA256(pepper, id)
  with a per-install 32-byte pepper file (chmod 0600).
- Opaque 256-bit session tokens stored hashed (SHA-256) in SQLite; HttpOnly +
  SameSite=Lax + Secure (when behind HTTPS / JAM_COOKIE_SECURE=1).
- Per-IP sliding-window rate limiting on signup/login (reads CF-Connecting-IP
  only from loopback peer).
- CSRF defense: requires `X-Requested-With: jam2027` + Origin host check on
  all mutating endpoints.
- Avatar uploads validated strictly by magic bytes (PNG/JPEG/WebP only; SVG/HTML
  rejected), atomic writes, served with `X-Content-Type-Options: nosniff` and
  `Content-Security-Policy: default-src 'none'`.
- All user data lives outside the git repo (default: /var/lib/jam2027) so
  `sudo jam-update` never overwrites accounts or progress.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import sys
import threading
import time
from collections import defaultdict, deque
from contextlib import contextmanager
from http import cookies
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HOST = os.environ.get("JAM_HOST", "127.0.0.1")
PORT = int(os.environ.get("JAM_PORT", "8787"))
DATA_DIR = Path(os.environ.get("JAM_DATA_DIR", "/var/lib/jam2027")).resolve()
FORCE_SECURE_COOKIE = os.environ.get("JAM_COOKIE_SECURE", "").strip() == "1"

DB_PATH = DATA_DIR / "jam.db"
AVATAR_DIR = DATA_DIR / "avatars"
PEPPER_PATH = DATA_DIR / ".pepper"

COOKIE_NAME = "jam_sid"
SESSION_TTL_SEC = 90 * 86400  # 90 days sliding
MAX_JSON_BYTES = 512 * 1024   # 512 KB for progress/auth JSON
MAX_AVATAR_REQ_BYTES = 2 * 1024 * 1024  # 2 MB raw JSON envelope
MAX_AVATAR_BYTES = 1024 * 1024          # 1 MB decoded image
MAX_NAME_LEN = 40

PUBLIC_ID_RE = re.compile(r"^[0-9a-f]{24}$")
DIGITS_16_RE = re.compile(r"^[1-9][0-9]{15}$")
DATA_URL_RE = re.compile(r"^data:image/(?:png|jpeg|jpg|webp);base64,([A-Za-z0-9+/=\s]+)$", re.IGNORECASE)
CTRL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]+")

# Thread-safe rate limiter: (bucket, ip) -> deque[timestamps]
_rl_lock = threading.Lock()
_rl_buckets: dict[tuple[str, str], deque[float]] = defaultdict(deque)
_rl_last_prune = time.monotonic()

_db_lock = threading.Lock()
_pepper: bytes = b""


def init_storage() -> None:
    global _pepper
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    AVATAR_DIR.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(DATA_DIR, 0o700)
        os.chmod(AVATAR_DIR, 0o700)
    except OSError:
        pass

    if PEPPER_PATH.exists():
        raw = PEPPER_PATH.read_bytes()
        if len(raw) < 32:
            raise RuntimeError(f"Pepper file {PEPPER_PATH} is too short; refusing to start.")
        _pepper = raw
    else:
        _pepper = secrets.token_bytes(32)
        tmp = PEPPER_PATH.with_suffix(".tmp")
        fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(_pepper)
        os.replace(tmp, PEPPER_PATH)

    with get_db() as conn:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        conn.execute("PRAGMA foreign_keys=ON")
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                public_id TEXT UNIQUE NOT NULL,
                account_hash TEXT UNIQUE NOT NULL,
                id_last4 TEXT NOT NULL,
                display_name TEXT NOT NULL DEFAULT '',
                avatar_file TEXT,
                avatar_mime TEXT,
                avatar_ver INTEGER NOT NULL DEFAULT 0,
                created_at INTEGER NOT NULL,
                last_login_at INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sessions (
                token_hash TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at INTEGER NOT NULL,
                expires_at INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_sessions_user ON sessions(user_id);
            CREATE INDEX IF NOT EXISTS idx_sessions_exp ON sessions(expires_at);

            CREATE TABLE IF NOT EXISTS progress (
                user_id INTEGER PRIMARY KEY,
                solved_json TEXT NOT NULL DEFAULT '{}',
                bookmarked_json TEXT NOT NULL DEFAULT '{}',
                blackbook_json TEXT NOT NULL DEFAULT '{}',
                theme TEXT NOT NULL DEFAULT '',
                updated_at INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """
        )
        # Clean up expired sessions on boot
        conn.execute("DELETE FROM sessions WHERE expires_at < ?", (int(time.time()),))
        conn.commit()


@contextmanager
def get_db():
    conn = sqlite3.connect(str(DB_PATH), timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
    finally:
        conn.close()


def hash_account_id(account_id: str) -> str:
    return hmac.new(_pepper, account_id.encode("ascii"), hashlib.sha256).hexdigest()


def hash_session_token(token: str) -> str:
    return hashlib.sha256(token.encode("ascii")).hexdigest()


def generate_16_digit_id() -> str:
    first = str(secrets.randbelow(9) + 1)
    rest = "".join(str(secrets.randbelow(10)) for _ in range(15))
    return first + rest


def format_16_digit_id(account_id: str) -> str:
    return f"{account_id[0:4]} {account_id[4:8]} {account_id[8:12]} {account_id[12:16]}"


def normalize_account_id(raw: object) -> str | None:
    if not isinstance(raw, str):
        return None
    cleaned = re.sub(r"[\s-]+", "", raw)
    if not DIGITS_16_RE.match(cleaned):
        return None
    return cleaned


def sanitize_display_name(raw: object) -> str:
    if not isinstance(raw, str):
        return ""
    cleaned = CTRL_CHARS_RE.sub("", raw).strip()
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    return cleaned[:MAX_NAME_LEN]


def detect_image_type(data: bytes) -> tuple[str, str] | None:
    """Strictly sniff magic bytes. Rejects SVG, HTML, GIF, executables."""
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) > 24:
        return ("image/png", "png")
    if data.startswith(b"\xff\xd8\xff") and len(data) > 16:
        return ("image/jpeg", "jpg")
    if len(data) >= 12 and data[0:4] == b"RIFF" and data[8:12] == b"WEBP":
        return ("image/webp", "webp")
    return None


def decode_avatar_data_url(data_url: object) -> tuple[bytes, str, str]:
    if not isinstance(data_url, str):
        raise ValueError("Invalid image payload.")
    m = DATA_URL_RE.match(data_url.strip())
    if not m:
        raise ValueError("Only PNG, JPEG, or WebP images are allowed.")
    b64 = re.sub(r"\s+", "", m.group(1))
    # Reject absurdly large b64 before decoding
    if len(b64) > (MAX_AVATAR_BYTES * 4 // 3) + 16:
        raise ValueError("Image is too large (max 1 MB).")
    try:
        raw = base64.b64decode(b64, validate=True)
    except Exception:
        raise ValueError("Malformed base64 image data.")
    if len(raw) == 0 or len(raw) > MAX_AVATAR_BYTES:
        raise ValueError("Image must be between 1 byte and 1 MB.")
    detected = detect_image_type(raw)
    if not detected:
        raise ValueError("Unsupported or corrupted image file (use PNG, JPEG, or WebP).")
    return raw, detected[0], detected[1]


def save_avatar_file(public_id: str, raw: bytes, ext: str, old_file: str | None) -> str:
    # Deterministic safe name with random suffix so CDN/browser cache busts cleanly
    fname = f"{public_id}_{secrets.token_hex(4)}.{ext}"
    dest = (AVATAR_DIR / fname).resolve()
    if dest.parent != AVATAR_DIR:
        raise ValueError("Invalid avatar path.")
    tmp = dest.with_suffix(".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(raw)
    os.replace(tmp, dest)
    if old_file and old_file != fname:
        remove_avatar_file(old_file)
    return fname


def remove_avatar_file(filename: str | None) -> None:
    if not filename or "/" in filename or "\\" in filename or ".." in filename:
        return
    p = (AVATAR_DIR / filename).resolve()
    if p.parent == AVATAR_DIR and p.exists():
        try:
            p.unlink()
        except OSError:
            pass


def check_rate_limit(bucket: str, ip: str, limit: int, window_sec: int) -> tuple[bool, int]:
    global _rl_last_prune
    now = time.monotonic()
    with _rl_lock:
        if now - _rl_last_prune > 300:
            stale_keys = [k for k, dq in _rl_buckets.items() if not dq or now - dq[-1] > 1800]
            for k in stale_keys:
                del _rl_buckets[k]
            _rl_last_prune = now

        dq = _rl_buckets[(bucket, ip)]
        cutoff = now - window_sec
        while dq and dq[0] < cutoff:
            dq.popleft()
        if len(dq) >= limit:
            retry_after = max(1, int(window_sec - (now - dq[0])))
            return False, retry_after
        dq.append(now)
        return True, 0


def serialize_user(row: sqlite3.Row) -> dict:
    avatar_url = None
    if row["avatar_file"]:
        avatar_url = f"/api/avatar/{row['public_id']}?v={row['avatar_ver']}"
    return {
        "public_id": row["public_id"],
        "display_name": row["display_name"],
        "id_last4": row["id_last4"],
        "avatar_url": avatar_url,
        "created_at": row["created_at"],
    }


def load_progress(conn: sqlite3.Connection, user_id: int) -> dict:
    row = conn.execute(
        "SELECT solved_json, bookmarked_json, blackbook_json, theme, updated_at FROM progress WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    if not row:
        return {"solved": {}, "bookmarked": {}, "blackbook": {}, "theme": "", "updated_at": 0}
    try:
        solved = json.loads(row["solved_json"])
    except Exception:
        solved = {}
    try:
        bookmarked = json.loads(row["bookmarked_json"])
    except Exception:
        bookmarked = {}
    try:
        blackbook = json.loads(row["blackbook_json"])
    except Exception:
        blackbook = {}
    return {
        "solved": solved if isinstance(solved, dict) else {},
        "bookmarked": bookmarked if isinstance(bookmarked, dict) else {},
        "blackbook": blackbook if isinstance(blackbook, dict) else {},
        "theme": row["theme"] if row["theme"] in ("light", "dark", "") else "",
        "updated_at": row["updated_at"],
    }


def sanitize_flag_map(raw: object, max_items: int = 1500) -> dict:
    if not isinstance(raw, dict):
        return {}
    out = {}
    for k, v in raw.items():
        if len(out) >= max_items:
            break
        if isinstance(k, str) and 0 < len(k) <= 64 and v:
            out[k] = 1
    return out


def sanitize_blackbook(raw: object, max_items: int = 500) -> dict:
    if not isinstance(raw, dict):
        return {}
    out = {}
    for k, v in raw.items():
        if len(out) >= max_items:
            break
        if not (isinstance(k, str) and 0 < len(k) <= 64 and isinstance(v, dict)):
            continue
        out[k] = {
            "tag": str(v.get("tag", "Conceptual Gap"))[:40],
            "note": CTRL_CHARS_RE.sub(" ", str(v.get("note", "")))[:1000],
            "ts": str(v.get("ts", ""))[:16],
            "module_id": str(v.get("module_id", ""))[:32],
            "subtopic": str(v.get("subtopic", ""))[:120],
            "source": str(v.get("source", ""))[:80],
        }
    return out


class JamAuthHandler(BaseHTTPRequestHandler):
    server_version = "jam-auth"
    sys_version = ""

    def log_message(self, format: str, *args) -> None:
        # Concise structured stdout log without tokens/account IDs
        sys.stderr.write(f"[jam-auth] {self.client_address[0]} {format % args}\n")

    def _client_ip(self) -> str:
        peer = self.client_address[0]
        if peer in ("127.0.0.1", "::1"):
            cf_ip = self.headers.get("CF-Connecting-IP", "").strip()
            if cf_ip and len(cf_ip) <= 45:
                return cf_ip
            xff = self.headers.get("X-Forwarded-For", "").split(",")[0].strip()
            if xff and len(xff) <= 45:
                return xff
        return peer

    def _is_https(self) -> bool:
        if FORCE_SECURE_COOKIE:
            return True
        proto = self.headers.get("X-Forwarded-Proto", "").split(",")[0].strip().lower()
        if proto == "https":
            return True
        cf_visitor = self.headers.get("CF-Visitor", "")
        return '"scheme":"https"' in cf_visitor.replace(" ", "").lower()

    def _send_json(self, status: int, data: dict, extra_headers: list[tuple[str, str]] | None = None) -> None:
        body = json.dumps(data, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        if extra_headers:
            for k, v in extra_headers:
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self, max_bytes: int = MAX_JSON_BYTES) -> dict:
        cl = self.headers.get("Content-Length")
        if cl is None:
            return {}
        try:
            length = int(cl)
        except ValueError:
            raise ValueError("Invalid Content-Length.")
        if length < 0 or length > max_bytes:
            raise OverflowError("Request body too large.")
        if length == 0:
            return {}
        raw = self.rfile.read(length)
        if len(raw) != length:
            raise ValueError("Incomplete request body.")
        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception:
            raise ValueError("Invalid JSON body.")
        if not isinstance(data, dict):
            raise ValueError("JSON body must be an object.")
        return data

    def _check_csrf(self) -> bool:
        if self.headers.get("X-Requested-With") != "jam2027":
            self._send_json(403, {"error": "Missing CSRF header."})
            return False
        origin = self.headers.get("Origin", "").strip()
        if origin:
            o_host = urlparse(origin).netloc.lower()
            req_host = (self.headers.get("X-Forwarded-Host") or self.headers.get("Host") or "").split(",")[0].strip().lower()
            if o_host and req_host and o_host != req_host:
                self._send_json(403, {"error": "Cross-origin request denied."})
                return False
        return True

    def _cookie_header(self, token: str, max_age: int) -> str:
        parts = [
            f"{COOKIE_NAME}={token}",
            "Path=/",
            f"Max-Age={max_age}",
            "HttpOnly",
            "SameSite=Lax",
        ]
        if self._is_https():
            parts.append("Secure")
        return "; ".join(parts)

    def _get_session_token(self) -> str | None:
        raw_cookie = self.headers.get("Cookie", "")
        if not raw_cookie:
            return None
        jar = cookies.SimpleCookie()
        try:
            jar.load(raw_cookie)
        except Exception:
            return None
        morsel = jar.get(COOKIE_NAME)
        if not morsel or not morsel.value or len(morsel.value) > 128:
            return None
        return morsel.value

    def _current_user(self, conn: sqlite3.Connection) -> tuple[sqlite3.Row | None, str | None]:
        token = self._get_session_token()
        if not token:
            return None, None
        th = hash_session_token(token)
        now = int(time.time())
        row = conn.execute(
            """
            SELECT u.*, s.expires_at
            FROM sessions s
            JOIN users u ON u.id = s.user_id
            WHERE s.token_hash = ? AND s.expires_at > ?
            """,
            (th, now),
        ).fetchone()
        if not row:
            return None, None
        # Sliding expiry refresh when less than half TTL remains
        if row["expires_at"] - now < SESSION_TTL_SEC // 2:
            conn.execute("UPDATE sessions SET expires_at = ? WHERE token_hash = ?", (now + SESSION_TTL_SEC, th))
            conn.commit()
        return row, th

    def _create_session(self, conn: sqlite3.Connection, user_id: int) -> str:
        token = secrets.token_urlsafe(32)
        now = int(time.time())
        conn.execute(
            "INSERT INTO sessions (token_hash, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)",
            (hash_session_token(token), user_id, now, now + SESSION_TTL_SEC),
        )
        # Opportunistically prune expired sessions
        if secrets.randbelow(20) == 0:
            conn.execute("DELETE FROM sessions WHERE expires_at < ?", (now,))
        return token

    # ── HTTP Dispatch ────────────────────────────────────────────────────────
    def do_GET(self) -> None:
        path = urlparse(self.path).path

        if path == "/api/health":
            self._send_json(200, {"ok": True})
            return

        if path == "/api/auth/me":
            with _db_lock, get_db() as conn:
                user, _ = self._current_user(conn)
                if not user:
                    self._send_json(200, {"authenticated": False})
                    return
                prog = load_progress(conn, user["id"])
                self._send_json(200, {"authenticated": True, "user": serialize_user(user), "progress": prog})
            return

        if path.startswith("/api/avatar/"):
            public_id = path[len("/api/avatar/"):].strip()
            if not PUBLIC_ID_RE.match(public_id):
                self._send_json(404, {"error": "Not found."})
                return
            with _db_lock, get_db() as conn:
                row = conn.execute(
                    "SELECT avatar_file, avatar_mime FROM users WHERE public_id = ?",
                    (public_id,),
                ).fetchone()
            if not row or not row["avatar_file"]:
                self._send_json(404, {"error": "Not found."})
                return
            fpath = (AVATAR_DIR / row["avatar_file"]).resolve()
            if fpath.parent != AVATAR_DIR or not fpath.is_file():
                self._send_json(404, {"error": "Not found."})
                return
            data = fpath.read_bytes()
            mime = row["avatar_mime"] if row["avatar_mime"] in ("image/png", "image/jpeg", "image/webp") else "application/octet-stream"
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'none'")
            self.send_header("Cache-Control", "private, max-age=86400")
            self.end_headers()
            self.wfile.write(data)
            return

        self._send_json(404, {"error": "Not found."})

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        if not self._check_csrf():
            return

        if path == "/api/auth/signup":
            self._handle_signup()
            return
        if path == "/api/auth/login":
            self._handle_login()
            return
        if path == "/api/auth/logout":
            self._handle_logout()
            return
        if path == "/api/profile/avatar":
            self._handle_avatar_upload()
            return

        self._send_json(404, {"error": "Not found."})

    def do_PATCH(self) -> None:
        path = urlparse(self.path).path
        if not self._check_csrf():
            return
        if path == "/api/profile":
            self._handle_profile_update()
            return
        self._send_json(404, {"error": "Not found."})

    def do_PUT(self) -> None:
        path = urlparse(self.path).path
        if not self._check_csrf():
            return
        if path == "/api/progress":
            self._handle_progress_put()
            return
        self._send_json(404, {"error": "Not found."})

    def do_DELETE(self) -> None:
        path = urlparse(self.path).path
        if not self._check_csrf():
            return
        if path == "/api/profile/avatar":
            self._handle_avatar_delete()
            return
        self._send_json(404, {"error": "Not found."})

    # ── Handlers ─────────────────────────────────────────────────────────────
    def _handle_signup(self) -> None:
        ip = self._client_ip()
        ok, retry = check_rate_limit("signup_hour", ip, limit=15, window_sec=3600)
        if not ok:
            self._send_json(429, {"error": f"Too many signups. Try again in {retry}s."}, [("Retry-After", str(retry))])
            return

        try:
            body = self._read_json(MAX_AVATAR_REQ_BYTES)
        except OverflowError:
            self._send_json(413, {"error": "Payload too large."})
            return
        except ValueError as e:
            self._send_json(400, {"error": str(e)})
            return

        display_name = sanitize_display_name(body.get("display_name", ""))
        avatar_bytes = None
        avatar_mime = None
        avatar_ext = None
        if body.get("avatar_data_url"):
            try:
                avatar_bytes, avatar_mime, avatar_ext = decode_avatar_data_url(body["avatar_data_url"])
            except ValueError as e:
                self._send_json(400, {"error": str(e)})
                return

        now = int(time.time())
        public_id = secrets.token_hex(12)  # 24 hex chars
        avatar_file = None
        try:
            if avatar_bytes is not None and avatar_ext is not None:
                avatar_file = save_avatar_file(public_id, avatar_bytes, avatar_ext, None)

            with _db_lock, get_db() as conn:
                account_id = ""
                for _ in range(10):
                    cand = generate_16_digit_id()
                    ah = hash_account_id(cand)
                    exists = conn.execute("SELECT 1 FROM users WHERE account_hash = ?", (ah,)).fetchone()
                    if not exists:
                        account_id = cand
                        break
                if not account_id:
                    raise RuntimeError("Could not allocate unique ID.")

                cur = conn.execute(
                    """
                    INSERT INTO users (public_id, account_hash, id_last4, display_name, avatar_file, avatar_mime, avatar_ver, created_at, last_login_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (public_id, hash_account_id(account_id), account_id[-4:], display_name, avatar_file, avatar_mime, 1 if avatar_file else 0, now, now),
                )
                uid = cur.lastrowid

                # Seed initial progress if guest sent any
                init_solved = sanitize_flag_map(body.get("solved"))
                init_book = sanitize_flag_map(body.get("bookmarked"))
                init_bb = sanitize_blackbook(body.get("blackbook"))
                init_theme = body.get("theme") if body.get("theme") in ("light", "dark") else ""
                conn.execute(
                    "INSERT INTO progress (user_id, solved_json, bookmarked_json, blackbook_json, theme, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
                    (uid, json.dumps(init_solved), json.dumps(init_book), json.dumps(init_bb), init_theme, now),
                )

                token = self._create_session(conn, uid)
                conn.commit()
                user_row = conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
                prog = load_progress(conn, uid)

            self._send_json(
                201,
                {
                    "account_id": account_id,
                    "account_id_formatted": format_16_digit_id(account_id),
                    "user": serialize_user(user_row),
                    "progress": prog,
                },
                [("Set-Cookie", self._cookie_header(token, SESSION_TTL_SEC))],
            )
        except Exception as e:
            if avatar_file:
                remove_avatar_file(avatar_file)
            self.log_message("signup error: %s", e)
            self._send_json(500, {"error": "Could not create account."})

    def _handle_login(self) -> None:
        t0 = time.monotonic()
        ip = self._client_ip()
        ok1, retry1 = check_rate_limit("login_min", ip, limit=10, window_sec=60)
        ok2, retry2 = check_rate_limit("login_15m", ip, limit=30, window_sec=900)
        if not ok1 or not ok2:
            retry = max(retry1, retry2)
            self._send_json(429, {"error": f"Too many attempts. Try again in {retry}s."}, [("Retry-After", str(retry))])
            return

        try:
            body = self._read_json(8192)
        except Exception:
            self._send_json(400, {"error": "Invalid request."})
            return

        account_id = normalize_account_id(body.get("account_id"))
        if not account_id:
            self._sleep_floor(t0, 0.08)
            self._send_json(400, {"error": "Enter a valid 16-digit account ID."})
            return

        ah = hash_account_id(account_id)
        with _db_lock, get_db() as conn:
            user = conn.execute("SELECT * FROM users WHERE account_hash = ?", (ah,)).fetchone()
            if not user or not hmac.compare_digest(user["account_hash"], ah):
                self._sleep_floor(t0, 0.08)
                self._send_json(401, {"error": "Account ID not found."})
                return

            now = int(time.time())
            conn.execute("UPDATE users SET last_login_at = ? WHERE id = ?", (now, user["id"]))
            token = self._create_session(conn, user["id"])
            conn.commit()
            prog = load_progress(conn, user["id"])

        self._send_json(
            200,
            {"user": serialize_user(user), "progress": prog},
            [("Set-Cookie", self._cookie_header(token, SESSION_TTL_SEC))],
        )

    def _sleep_floor(self, start: float, floor_sec: float) -> None:
        rem = floor_sec - (time.monotonic() - start)
        if rem > 0:
            time.sleep(rem)

    def _handle_logout(self) -> None:
        with _db_lock, get_db() as conn:
            _, th = self._current_user(conn)
            if th:
                conn.execute("DELETE FROM sessions WHERE token_hash = ?", (th,))
                conn.commit()
        self._send_json(200, {"ok": True}, [("Set-Cookie", self._cookie_header("", 0))])

    def _handle_profile_update(self) -> None:
        try:
            body = self._read_json(8192)
        except Exception:
            self._send_json(400, {"error": "Invalid request."})
            return

        with _db_lock, get_db() as conn:
            user, _ = self._current_user(conn)
            if not user:
                self._send_json(401, {"error": "Sign in required."})
                return
            name = sanitize_display_name(body.get("display_name", user["display_name"]))
            conn.execute("UPDATE users SET display_name = ? WHERE id = ?", (name, user["id"]))
            conn.commit()
            updated = conn.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
        self._send_json(200, {"user": serialize_user(updated)})

    def _handle_avatar_upload(self) -> None:
        ip = self._client_ip()
        ok, retry = check_rate_limit("avatar", ip, limit=20, window_sec=300)
        if not ok:
            self._send_json(429, {"error": f"Too many uploads. Try again in {retry}s."}, [("Retry-After", str(retry))])
            return

        try:
            body = self._read_json(MAX_AVATAR_REQ_BYTES)
        except OverflowError:
            self._send_json(413, {"error": "Image payload too large (max 1 MB)."})
            return
        except ValueError as e:
            self._send_json(400, {"error": str(e)})
            return

        try:
            raw, mime, ext = decode_avatar_data_url(body.get("data_url"))
        except ValueError as e:
            self._send_json(400, {"error": str(e)})
            return

        with _db_lock, get_db() as conn:
            user, _ = self._current_user(conn)
            if not user:
                self._send_json(401, {"error": "Sign in required."})
                return
            new_file = save_avatar_file(user["public_id"], raw, ext, user["avatar_file"])
            conn.execute(
                "UPDATE users SET avatar_file = ?, avatar_mime = ?, avatar_ver = avatar_ver + 1 WHERE id = ?",
                (new_file, mime, user["id"]),
            )
            conn.commit()
            updated = conn.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
        self._send_json(200, {"user": serialize_user(updated)})

    def _handle_avatar_delete(self) -> None:
        with _db_lock, get_db() as conn:
            user, _ = self._current_user(conn)
            if not user:
                self._send_json(401, {"error": "Sign in required."})
                return
            if user["avatar_file"]:
                remove_avatar_file(user["avatar_file"])
            conn.execute(
                "UPDATE users SET avatar_file = NULL, avatar_mime = NULL, avatar_ver = avatar_ver + 1 WHERE id = ?",
                (user["id"],),
            )
            conn.commit()
            updated = conn.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
        self._send_json(200, {"user": serialize_user(updated)})

    def _handle_progress_put(self) -> None:
        try:
            body = self._read_json(MAX_JSON_BYTES)
        except OverflowError:
            self._send_json(413, {"error": "Progress payload too large."})
            return
        except ValueError as e:
            self._send_json(400, {"error": str(e)})
            return

        solved = sanitize_flag_map(body.get("solved"))
        bookmarked = sanitize_flag_map(body.get("bookmarked"))
        blackbook = sanitize_blackbook(body.get("blackbook"))
        theme = body.get("theme") if body.get("theme") in ("light", "dark") else ""
        now = int(time.time())

        with _db_lock, get_db() as conn:
            user, _ = self._current_user(conn)
            if not user:
                self._send_json(401, {"error": "Sign in required."})
                return
            conn.execute(
                """
                INSERT INTO progress (user_id, solved_json, bookmarked_json, blackbook_json, theme, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    solved_json = excluded.solved_json,
                    bookmarked_json = excluded.bookmarked_json,
                    blackbook_json = excluded.blackbook_json,
                    theme = excluded.theme,
                    updated_at = excluded.updated_at
                """,
                (user["id"], json.dumps(solved), json.dumps(bookmarked), json.dumps(blackbook), theme, now),
            )
            conn.commit()
        self._send_json(200, {"ok": True, "updated_at": now})


def main() -> None:
    init_storage()
    srv = ThreadingHTTPServer((HOST, PORT), JamAuthHandler)
    srv.daemon_threads = True
    print(f"[jam-auth] Listening on http://{HOST}:{PORT} (data: {DATA_DIR})", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
