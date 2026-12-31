#!/usr/bin/env bash
# ==============================================================================
# Enable Multi-User 16-Digit Login, PFP & SQLite Sync on Oracle + Tunnel VPS
#
# Assumptions:
#   - Repo is already cloned at /srv/jam2027-physics
#   - Caddy is listening on 127.0.0.1:8080 behind Cloudflare Tunnel
#   - Zero ports opened; Docker and iptables are NEVER touched!
# ==============================================================================
set -euo pipefail

APP_DIR="/srv/jam2027-physics"
DATA_DIR="/var/lib/jam2027"
SERVICE_NAME="jam2027-auth.service"
CADDYFILE="/etc/caddy/Caddyfile"

[[ "${EUID}" -eq 0 ]] || { echo "Run with sudo: sudo bash $0"; exit 1; }
[[ -d "${APP_DIR}/.git" ]] || { echo "Missing ${APP_DIR} — clone repo first."; exit 1; }
command -v python3 >/dev/null || { echo "python3 is required."; exit 1; }
command -v caddy >/dev/null || { echo "caddy is required."; exit 1; }

echo "[1/5] Updating ${APP_DIR} from origin/main..."
git -C "$APP_DIR" config core.fileMode false
if command -v jam-update >/dev/null 2>&1; then
  jam-update
else
  git -C "$APP_DIR" fetch --depth=1 origin main
  git -C "$APP_DIR" checkout -f -B main origin/main
  git -C "$APP_DIR" clean -fd
  chown -R root:caddy "$APP_DIR"
  find "$APP_DIR" -type d -exec chmod 750 {} +
  find "$APP_DIR" -type f -exec chmod 640 {} +
  chmod -R go-rwx "${APP_DIR}/.git"
fi

echo "[2/5] Creating dedicated user 'jamauth', data dir ${DATA_DIR}, and installing backend..."
id -u jamauth >/dev/null 2>&1 || useradd --system --home "$DATA_DIR" --shell /usr/sbin/nologin jamauth
mkdir -p "${DATA_DIR}/avatars" /usr/local/lib/jam2027
chown -R jamauth:jamauth "$DATA_DIR"
chmod 700 "$DATA_DIR" "${DATA_DIR}/avatars"

# Install backend outside APP_DIR so `sudo jam-update` chowning APP_DIR never breaks permissions
install -o root -g jamauth -m 640 "${APP_DIR}/server/jam_auth_server.py" /usr/local/lib/jam2027/jam_auth_server.py
chown root:jamauth /usr/local/lib/jam2027
chmod 750 /usr/local/lib/jam2027

echo "[3/5] Installing and starting ${SERVICE_NAME}..."
install -m 644 "${APP_DIR}/deploy/${SERVICE_NAME}" "/etc/systemd/system/${SERVICE_NAME}"
systemctl daemon-reload
systemctl enable --now "$SERVICE_NAME"
systemctl restart "$SERVICE_NAME"
sleep 1
systemctl is-active --quiet "$SERVICE_NAME" || { journalctl -u "$SERVICE_NAME" -n 30 --no-pager; exit 1; }

echo "[4/5] Updating ${CADDYFILE} (backing up old config first)..."
cp "$CADDYFILE" "${CADDYFILE}.bak.$(date +%s)"
tmp_cf="$(mktemp)"
cp "${APP_DIR}/deploy/Caddyfile.tunnel.example" "$tmp_cf"
caddy fmt --overwrite "$tmp_cf" >/dev/null
caddy validate --config "$tmp_cf" --adapter caddyfile >/dev/null
install -m 644 "$tmp_cf" "$CADDYFILE"
rm -f "$tmp_cf"
systemctl restart caddy
sleep 1
systemctl is-active --quiet caddy || { journalctl -u caddy -n 25 --no-pager; exit 1; }

echo "[5/5] Running health checks..."
curl -fsS http://127.0.0.1:8787/api/health && echo ""
curl -fsS http://127.0.0.1:8080/api/health && echo ""
code_srv="$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/server/jam_auth_server.py)"
code_git="$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/.git/config)"
echo "/server/jam_auth_server.py -> HTTP ${code_srv} (expected 404)"
echo "/.git/config               -> HTTP ${code_git} (expected 404)"
echo ""
echo "Done! User DB lives at ${DATA_DIR}/jam.db (untouched by sudo jam-update)."
echo "Logs: sudo journalctl -u ${SERVICE_NAME} -f"
