#!/usr/bin/env bash
# ==============================================================================
# IIT JAM 2027 Physics (PH) — Production VPS Deploy Script (Ubuntu / Debian)
#
# Installs Caddy (automatic Let's Encrypt HTTPS + HTTP/3), configures UFW safely,
# clones/updates the repo cleanly into /srv/jam2027-physics, blocks dotfiles &
# internal dirs, validates config before reload, creates `jam-update` helper,
# and optionally installs a daily systemd auto-update timer.
#
# Usage:
#   sudo bash vps_deploy.sh --domain physics.yourdomain.com
#   sudo bash vps_deploy.sh --domain yourdomain.com --www --email you@example.com
#   sudo bash vps_deploy.sh --domain physics.yourdomain.com --auto-update
#   bash vps_deploy.sh --domain physics.yourdomain.com --dry-run
# ==============================================================================
set -euo pipefail
IFS=$'\n\t'

REPO_URL="https://github.com/1k-7/jam2027-physics.git"
BRANCH="main"
APP_DIR="/srv/jam2027-physics"
CADDYFILE="/etc/caddy/Caddyfile"
LOG_DIR="/var/log/caddy"
DOMAIN=""
EMAIL=""
ENABLE_WWW=0
AUTO_UPDATE=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: sudo bash vps_deploy.sh --domain <domain> [options]

Required:
  -d, --domain <domain>    Domain or subdomain (e.g., physics.example.com)

Options:
  -e, --email <email>      Email for Let's Encrypt expiry notices (recommended)
  -w, --www                Also redirect www.<domain> -> <domain> (use for apex domains)
  -b, --branch <branch>    Git branch to deploy (default: main)
      --dir <path>         Install directory (default: /srv/jam2027-physics)
      --repo <url>         Git repository URL
      --auto-update        Install daily systemd timer to run `jam-update`
      --dry-run            Validate args and print generated Caddyfile without changing system
  -h, --help               Show this help
EOF
}

log()  { printf '[%s] %s\n' "$(date +'%H:%M:%S')" "$*"; }
warn() { printf '[%s] WARN: %s\n' "$(date +'%H:%M:%S')" "$*" >&2; }
die()  { printf '[%s] ERROR: %s\n' "$(date +'%H:%M:%S')" "$*" >&2; exit 1; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    -d|--domain)   DOMAIN="${2:-}"; shift 2 ;;
    -e|--email)    EMAIL="${2:-}"; shift 2 ;;
    -w|--www)      ENABLE_WWW=1; shift ;;
    -b|--branch)   BRANCH="${2:-}"; shift 2 ;;
    --dir)         APP_DIR="${2:-}"; shift 2 ;;
    --repo)        REPO_URL="${2:-}"; shift 2 ;;
    --auto-update) AUTO_UPDATE=1; shift ;;
    --dry-run)     DRY_RUN=1; shift ;;
    -h|--help)     usage; exit 0 ;;
    *)             die "Unknown argument: $1 (run with --help)" ;;
  esac
done

# Strip accidental scheme or trailing slash
DOMAIN="${DOMAIN#http://}"
DOMAIN="${DOMAIN#https://}"
DOMAIN="${DOMAIN%%/*}"
DOMAIN="${DOMAIN,,}"

[[ -n "$DOMAIN" ]] || { usage; die "Missing --domain"; }
[[ "$DOMAIN" =~ ^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$ ]] \
  || die "Invalid domain format: '$DOMAIN'"

if [[ -n "$EMAIL" ]] && ! [[ "$EMAIL" =~ ^[^[:space:]@]+@[^[:space:]@]+\.[^[:space:]@]+$ ]]; then
  die "Invalid email format: '$EMAIL'"
fi

[[ "$BRANCH" =~ ^[A-Za-z0-9._/-]+$ ]] || die "Invalid branch name: '$BRANCH'"
[[ "$APP_DIR" =~ ^/[A-Za-z0-9._/-]+$ && "$APP_DIR" != "/" ]] || die "Invalid install dir: '$APP_DIR'"

render_caddyfile() {
  if [[ -n "$EMAIL" ]]; then
    cat <<EOF
{
    email ${EMAIL}
}

EOF
  fi

  if [[ "$ENABLE_WWW" -eq 1 && "$DOMAIN" != www.* ]]; then
    cat <<EOF
www.${DOMAIN} {
    redir https://${DOMAIN}{uri} permanent
}

EOF
  fi

  cat <<EOF
${DOMAIN} {
    root * ${APP_DIR}
    encode zstd gzip

    # Block dotfiles (.git, .env, etc.) and internal scripts/configs (allow ACME)
    @blocked {
        path /.* /.*/ /scripts/* /deploy/* /_headers
        not path /.well-known/*
    }
    respond @blocked 404

    # Security headers
    header {
        Strict-Transport-Security "max-age=31536000; includeSubDomains"
        X-Content-Type-Options "nosniff"
        X-Frame-Options "SAMEORIGIN"
        Referrer-Policy "strict-origin-when-cross-origin"
        Permissions-Policy "camera=(), microphone=(), geolocation=()"
        -Server
    }

    # Downloadable PDFs & ZIP archive
    @exports path /exports/*.pdf /exports/*.zip
    header @exports {
        Content-Disposition "attachment"
        Cache-Control "public, max-age=86400"
    }

    # Short cache for HTML so updates show up quickly
    @html path / *.html
    header @html Cache-Control "public, max-age=300, must-revalidate"

    # Longer cache for versioned/static assets
    @static path *.css *.js *.svg *.png *.ico *.json
    header @static Cache-Control "public, max-age=604800"

    file_server

    log {
        output file ${LOG_DIR}/jam2027-access.log {
            roll_size 10MiB
            roll_keep 5
        }
    }
}
EOF
}

if [[ "$DRY_RUN" -eq 1 ]]; then
  log "DRY RUN — validated domain='${DOMAIN}' branch='${BRANCH}' dir='${APP_DIR}' www=${ENABLE_WWW} auto_update=${AUTO_UPDATE}"
  printf '\n--- Generated Caddyfile ---\n'
  render_caddyfile
  printf -- '---------------------------\n'
  exit 0
fi

# Must be root on Ubuntu/Debian
[[ "${EUID}" -eq 0 ]] || die "Run with sudo: sudo bash vps_deploy.sh --domain ${DOMAIN}"
command -v apt-get >/dev/null 2>&1 || die "This script targets Ubuntu/Debian (apt-get not found)."

# 1. Install dependencies (git, curl, dnsutils, ufw, caddy)
log "Installing required system packages..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq curl git ca-certificates gnupg debian-keyring debian-archive-keyring apt-transport-https ufw dnsutils >/dev/null

if ! command -v caddy >/dev/null 2>&1; then
  log "Adding official Caddy apt repository and installing Caddy..."
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | gpg --dearmor --yes -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | tee /etc/apt/sources.list.d/caddy-stable.list >/dev/null
  chmod o+r /usr/share/keyrings/caddy-stable-archive-keyring.gpg /etc/apt/sources.list.d/caddy-stable.list
  apt-get update -qq
  apt-get install -y -qq caddy >/dev/null
fi

# Ensure caddy system user exists
id -u caddy >/dev/null 2>&1 || useradd --system --home /var/lib/caddy --create-home --shell /usr/sbin/nologin caddy

# 2. Clone or update repository cleanly
deploy_repo() {
  if [[ -d "${APP_DIR}/.git" ]]; then
    log "Updating existing repository in ${APP_DIR} (branch: ${BRANCH})..."
    git -C "$APP_DIR" remote set-url origin "$REPO_URL"
    git -C "$APP_DIR" fetch --depth=1 origin "$BRANCH"
    git -C "$APP_DIR" checkout -B "$BRANCH" "origin/${BRANCH}"
    git -C "$APP_DIR" clean -fd
  else
    log "Cloning ${REPO_URL} (branch: ${BRANCH}) into ${APP_DIR}..."
    local tmp_dir
    tmp_dir="$(mktemp -d "${APP_DIR}.tmp.XXXXXX")"
    trap 'rm -rf "$tmp_dir"' RETURN
    git clone --depth=1 --branch "$BRANCH" "$REPO_URL" "$tmp_dir"
    [[ -f "${tmp_dir}/portal/index.html" ]] || die "Cloned repo missing portal/index.html"
    [[ -f "${tmp_dir}/index.html" ]] || die "Cloned repo missing root index.html"
    mkdir -p "$(dirname "$APP_DIR")"
    if [[ -d "$APP_DIR" ]]; then
      mv "$APP_DIR" "${APP_DIR}.bak.$(date +%s)"
    fi
    mv "$tmp_dir" "$APP_DIR"
    trap - RETURN
  fi

  # Verify required artifacts exist
  [[ -f "${APP_DIR}/portal/index.html" ]] || die "Missing ${APP_DIR}/portal/index.html"
  [[ -f "${APP_DIR}/exports/JAM2027_Physics_Core_QBank_224_Solved.pdf" ]] || warn "Core QBank PDF not found in exports/"

  # Read-only permissions for Caddy
  chown -R root:caddy "$APP_DIR"
  find "$APP_DIR" -type d -exec chmod 750 {} +
  find "$APP_DIR" -type f -exec chmod 640 {} +
  # Keep .git unreadable to Caddy as defense-in-depth alongside Caddyfile rule
  [[ -d "${APP_DIR}/.git" ]] && chmod -R go-rwx "${APP_DIR}/.git"
}

deploy_repo

# 3. Install `jam-update` helper for zero-hassle future updates
log "Installing /usr/local/bin/jam-update helper..."
cat <<EOF > /usr/local/bin/jam-update
#!/usr/bin/env bash
set -euo pipefail
git -C "${APP_DIR}" fetch --depth=1 origin "${BRANCH}"
git -C "${APP_DIR}" checkout -B "${BRANCH}" "origin/${BRANCH}"
git -C "${APP_DIR}" clean -fd
chown -R root:caddy "${APP_DIR}"
find "${APP_DIR}" -type d -exec chmod 750 {} +
find "${APP_DIR}" -type f -exec chmod 640 {} +
[[ -d "${APP_DIR}/.git" ]] && chmod -R go-rwx "${APP_DIR}/.git"
echo "Updated ${DOMAIN} to commit \$(git -C "${APP_DIR}" rev-parse --short HEAD)"
EOF
chmod 755 /usr/local/bin/jam-update

# 4. Optional daily auto-update systemd timer
if [[ "$AUTO_UPDATE" -eq 1 ]]; then
  log "Enabling daily systemd auto-update timer (jam-update.timer)..."
  cat <<'EOF' > /etc/systemd/system/jam-update.service
[Unit]
Description=Update IIT JAM 2027 Physics static site from GitHub
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/local/bin/jam-update
EOF
  cat <<'EOF' > /etc/systemd/system/jam-update.timer
[Unit]
Description=Daily update check for IIT JAM 2027 Physics site

[Timer]
OnCalendar=daily
RandomizedDelaySec=1800
Persistent=true

[Install]
WantedBy=timers.target
EOF
  systemctl daemon-reload
  systemctl enable --now jam-update.timer
fi

# 5. Configure Caddy with backup + validation before reload
mkdir -p "$LOG_DIR"
chown caddy:caddy "$LOG_DIR"
chmod 750 "$LOG_DIR"

if [[ -f "$CADDYFILE" ]]; then
  cp "$CADDYFILE" "${CADDYFILE}.bak.$(date +%s)"
fi

tmp_cf="$(mktemp)"
render_caddyfile > "$tmp_cf"
log "Validating generated Caddyfile..."
caddy fmt --overwrite "$tmp_cf" >/dev/null
caddy validate --config "$tmp_cf" --adapter caddyfile >/dev/null
install -m 644 "$tmp_cf" "$CADDYFILE"
rm -f "$tmp_cf"

# 6. Configure UFW safely (NEVER lock out SSH!)
log "Configuring UFW firewall rules (SSH, 80/tcp, 443/tcp, 443/udp)..."
SSH_PORT="22"
if [[ -n "${SSH_CONNECTION:-}" ]]; then
  SSH_PORT="$(awk '{print $4}' <<< "$SSH_CONNECTION")"
fi
ufw allow "${SSH_PORT}/tcp" comment 'SSH' >/dev/null
ufw allow OpenSSH >/dev/null 2>&1 || true
ufw allow 80/tcp comment 'HTTP (ACME + redirect)' >/dev/null
ufw allow 443/tcp comment 'HTTPS' >/dev/null
ufw allow 443/udp comment 'HTTP/3 (QUIC)' >/dev/null
ufw --force enable >/dev/null

# 7. Enable & reload Caddy
systemctl enable caddy >/dev/null
if systemctl is-active --quiet caddy; then
  systemctl reload caddy
else
  systemctl restart caddy
fi

sleep 2
systemctl is-active --quiet caddy || { journalctl -u caddy -n 40 --no-pager; die "Caddy failed to start!"; }

# 8. DNS & live verification
PUBLIC_IP="$(curl -fsS --max-time 5 https://api.ipify.org 2>/dev/null || curl -fsS --max-time 5 https://ifconfig.me 2>/dev/null || echo 'unknown')"
RESOLVED_IPS="$(dig +short A "$DOMAIN" | tr '\n' ' ' || true)"

log "Deploy complete!"
echo ""
echo "  Site URL     : https://${DOMAIN}/"
echo "  Install dir  : ${APP_DIR}"
echo "  Commit       : $(git -C "$APP_DIR" rev-parse --short HEAD)"
echo "  VPS IPv4     : ${PUBLIC_IP}"
echo "  DNS A record : ${RESOLVED_IPS:-<none found yet>}"
echo "  Update cmd   : sudo jam-update"
echo "  Caddy logs   : sudo journalctl -u caddy -f"
echo ""

if [[ "$PUBLIC_IP" != "unknown" && "$RESOLVED_IPS" != *"$PUBLIC_IP"* ]]; then
  warn "DNS for ${DOMAIN} does not yet point to ${PUBLIC_IP}."
  warn "Add an A record (${DOMAIN} -> ${PUBLIC_IP}) at your DNS provider; Caddy will auto-issue HTTPS once it propagates."
else
  log "Checking live HTTPS endpoint..."
  if curl -fsSIL --max-time 15 "https://${DOMAIN}/portal/index.html" | head -n 1; then
    log "HTTPS is LIVE! Checking .git is blocked..."
    CODE="$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "https://${DOMAIN}/.git/config" || echo 'err')"
    log ".git/config returned HTTP ${CODE} (expected 404)."
  else
    warn "HTTPS check did not return 200 yet — Let's Encrypt issuance may still be in progress (check: sudo journalctl -u caddy -n 40 --no-pager)."
  fi
fi
