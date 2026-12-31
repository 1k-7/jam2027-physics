#!/usr/bin/env bash
# ==============================================================================
# IIT JAM 2027 Physics (PH) — Multi-Domain Safe VPS Deploy Script (Ubuntu/Debian)
#
# SAFE on VPS servers already hosting other domains!
#   - Caddy mode : writes an isolated /etc/caddy/sites/<domain>.caddy snippet and
#                  ensures `import /etc/caddy/sites/*.caddy` is in /etc/caddy/Caddyfile
#                  (NEVER overwrites your existing domain blocks!).
#   - Nginx mode : writes an isolated /etc/nginx/sites-available/<domain>.conf,
#                  validates with `nginx -t`, reloads gracefully, and runs certbot
#                  only for this domain (NEVER touches other sites!).
#   - Auto mode  : detects whether Nginx or Caddy is already running and matches it;
#                  refuses safely if Apache/unknown service owns port 80/443.
#
# Usage:
#   sudo bash vps_deploy.sh --domain physics.yourdomain.com
#   sudo bash vps_deploy.sh --domain physics.yourdomain.com --server nginx --email you@example.com
#   sudo bash vps_deploy.sh --domain yourdomain.com --www --email you@example.com --auto-update
#   bash vps_deploy.sh --domain physics.yourdomain.com --server caddy --dry-run
#   bash vps_deploy.sh --domain physics.yourdomain.com --server nginx --dry-run
# ==============================================================================
set -euo pipefail
IFS=$'\n\t'

REPO_URL="https://github.com/1k-7/jam2027-physics.git"
BRANCH="main"
APP_DIR="/srv/jam2027-physics"
CADDYFILE="/etc/caddy/Caddyfile"
CADDY_SITES_DIR="/etc/caddy/sites"
LOG_DIR="/var/log/caddy"
DOMAIN=""
EMAIL=""
SERVER="auto"
ENABLE_WWW=0
AUTO_UPDATE=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: sudo bash vps_deploy.sh --domain <domain> [options]

Required:
  -d, --domain <domain>      Domain or subdomain (e.g., physics.example.com)

Options:
  -s, --server <mode>        auto | caddy | nginx (default: auto)
  -e, --email <email>        Email for Let's Encrypt expiry notices (recommended)
  -w, --www                  Also redirect www.<domain> -> <domain> (for apex domains)
  -b, --branch <branch>      Git branch to deploy (default: main)
      --dir <path>           Install directory (default: /srv/jam2027-physics)
      --repo <url>           Git repository URL
      --auto-update          Install daily systemd timer to run `jam-update`
      --dry-run              Validate args and print generated site config only
  -h, --help                 Show this help
EOF
}

log()  { printf '[%s] %s\n' "$(date +'%H:%M:%S')" "$*"; }
warn() { printf '[%s] WARN: %s\n' "$(date +'%H:%M:%S')" "$*" >&2; }
die()  { printf '[%s] ERROR: %s\n' "$(date +'%H:%M:%S')" "$*" >&2; exit 1; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    -d|--domain)   DOMAIN="${2:-}"; shift 2 ;;
    -s|--server)   SERVER="${2:-}"; shift 2 ;;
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

# Normalize and strictly validate domain
DOMAIN="${DOMAIN#http://}"
DOMAIN="${DOMAIN#https://}"
DOMAIN="${DOMAIN%%/*}"
DOMAIN="${DOMAIN,,}"

[[ -n "$DOMAIN" ]] || { usage; die "Missing --domain"; }
[[ "$DOMAIN" =~ ^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$ ]] \
  || die "Invalid domain format: '$DOMAIN'"

SERVER="${SERVER,,}"
[[ "$SERVER" =~ ^(auto|caddy|nginx)$ ]] || die "Invalid --server value: '$SERVER' (use auto|caddy|nginx)"

if [[ -n "$EMAIL" ]] && ! [[ "$EMAIL" =~ ^[^[:space:]@]+@[^[:space:]@]+\.[^[:space:]@]+$ ]]; then
  die "Invalid email format: '$EMAIL'"
fi

[[ "$BRANCH" =~ ^[A-Za-z0-9._/-]+$ ]] || die "Invalid branch name: '$BRANCH'"
[[ "$APP_DIR" =~ ^/[A-Za-z0-9._/-]+$ && "$APP_DIR" != "/" ]] || die "Invalid install dir: '$APP_DIR'"

render_caddy_site() {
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
        path /.* /.*/* /scripts/* /deploy/* /_headers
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

    # Short cache for HTML/CSS/JS so updates always stay in sync
    @html path / *.html *.css *.js
    header @html Cache-Control "public, max-age=300, must-revalidate"

    # Longer cache for immutable-ish static assets
    @static path *.svg *.png *.ico *.json
    header @static Cache-Control "public, max-age=604800"

    file_server

    log {
        output file ${LOG_DIR}/${DOMAIN}.log {
            roll_size 10MiB
            roll_keep 5
        }
    }
}
EOF
}

render_nginx_site() {
  local server_names="${DOMAIN}"
  if [[ "$ENABLE_WWW" -eq 1 && "$DOMAIN" != www.* ]]; then
    server_names="${DOMAIN} www.${DOMAIN}"
  fi

  cat <<EOF
server {
    listen 80;
    listen [::]:80;
    server_name ${server_names};
    root ${APP_DIR};
    index index.html;

    server_tokens off;
    gzip on;
    gzip_types text/plain text/css application/javascript application/json image/svg+xml;

    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;

    # Allow Let's Encrypt ACME challenge, block all other dotfiles & internal dirs
    location ^~ /.well-known/acme-challenge/ {
        allow all;
    }

    location ~ /\. {
        return 404;
    }

    location ~ ^/(scripts|deploy)/|_headers$ {
        return 404;
    }

    location ~* \.(pdf|zip)$ {
        add_header Content-Disposition "attachment" always;
        expires 1d;
    }

    location ~* \.(svg|png|ico|json)$ {
        expires 7d;
        add_header Cache-Control "public";
    }

    location ~* \.(html|css|js)$ {
        add_header Cache-Control "public, max-age=300, must-revalidate";
    }

    location / {
        try_files \$uri \$uri/ =404;
    }

    access_log /var/log/nginx/${DOMAIN}.access.log;
    error_log  /var/log/nginx/${DOMAIN}.error.log;
}
EOF
}

if [[ "$DRY_RUN" -eq 1 ]]; then
  mode="$SERVER"
  [[ "$mode" == "auto" ]] && mode="caddy"
  log "DRY RUN — mode='${mode}' domain='${DOMAIN}' branch='${BRANCH}' dir='${APP_DIR}' www=${ENABLE_WWW} auto_update=${AUTO_UPDATE}"
  if [[ "$mode" == "nginx" ]]; then
    printf '\n--- Isolated file: /etc/nginx/sites-available/%s.conf ---\n' "$DOMAIN"
    render_nginx_site
  else
    printf '\n--- Isolated file: /etc/caddy/sites/%s.caddy ---\n' "$DOMAIN"
    render_caddy_site
    printf '\n--- Ensured line in /etc/caddy/Caddyfile ---\nimport /etc/caddy/sites/*.caddy\n'
  fi
  printf -- '----------------------------------------------\n'
  exit 0
fi

# Must be root on Ubuntu/Debian
[[ "${EUID}" -eq 0 ]] || die "Run with sudo: sudo bash vps_deploy.sh --domain ${DOMAIN}"
command -v apt-get >/dev/null 2>&1 || die "This script targets Ubuntu/Debian (apt-get not found)."

# Detect existing web server safely so we NEVER fight over port 80/443
if [[ "$SERVER" == "auto" ]]; then
  if systemctl is-active --quiet nginx 2>/dev/null; then
    SERVER="nginx"
    log "Detected active Nginx — adding an isolated vhost without touching existing domains."
  elif systemctl is-active --quiet caddy 2>/dev/null; then
    SERVER="caddy"
    log "Detected active Caddy — adding an isolated site snippet without overwriting existing domains."
  elif systemctl is-active --quiet apache2 2>/dev/null || systemctl is-active --quiet httpd 2>/dev/null; then
    die "Apache is currently running on this VPS. Add a VirtualHost pointing to ${APP_DIR} (or proxy to a local port) instead of installing Caddy/Nginx on top of it."
  else
    SERVER="caddy"
    log "No existing web server detected — installing Caddy (automatic HTTPS + HTTP/3)."
  fi
fi

# Guard against explicitly picking the wrong server while another owns 80/443
if [[ "$SERVER" == "caddy" ]] && systemctl is-active --quiet nginx 2>/dev/null; then
  die "Nginx is already active on ports 80/443. Re-run with --server nginx to safely coexist with your existing domains."
fi
if [[ "$SERVER" == "nginx" ]] && systemctl is-active --quiet caddy 2>/dev/null; then
  die "Caddy is already active on ports 80/443. Re-run with --server caddy to safely coexist with your existing domains."
fi

# 1. Install base packages
log "Installing required system packages..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq curl git ca-certificates gnupg debian-keyring debian-archive-keyring apt-transport-https ufw dnsutils >/dev/null

if [[ "$SERVER" == "caddy" ]]; then
  WEB_GROUP="caddy"
  if ! command -v caddy >/dev/null 2>&1; then
    log "Adding official Caddy apt repository and installing Caddy..."
    curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | gpg --dearmor --yes -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
    curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | tee /etc/apt/sources.list.d/caddy-stable.list >/dev/null
    chmod o+r /usr/share/keyrings/caddy-stable-archive-keyring.gpg /etc/apt/sources.list.d/caddy-stable.list
    apt-get update -qq
    apt-get install -y -qq caddy >/dev/null
  fi
  id -u caddy >/dev/null 2>&1 || useradd --system --home /var/lib/caddy --create-home --shell /usr/sbin/nologin caddy
else
  WEB_GROUP="www-data"
  apt-get install -y -qq nginx certbot python3-certbot-nginx >/dev/null
fi

# 2. Clone or update repository cleanly into APP_DIR
deploy_repo() {
  if [[ -d "${APP_DIR}/.git" ]]; then
    log "Updating existing repository in ${APP_DIR} (branch: ${BRANCH})..."
    git -C "$APP_DIR" config core.fileMode false
    git -C "$APP_DIR" remote set-url origin "$REPO_URL"
    git -C "$APP_DIR" fetch --depth=1 origin "$BRANCH"
    git -C "$APP_DIR" checkout -f -B "$BRANCH" "origin/${BRANCH}"
    git -C "$APP_DIR" clean -fd
  else
    log "Cloning ${REPO_URL} (branch: ${BRANCH}) into ${APP_DIR}..."
    local tmp_dir
    tmp_dir="$(mktemp -d "${APP_DIR}.tmp.XXXXXX")"
    trap 'rm -rf "$tmp_dir"' RETURN
    git clone --depth=1 --branch "$BRANCH" "$REPO_URL" "$tmp_dir"
    git -C "$tmp_dir" config core.fileMode false
    [[ -f "${tmp_dir}/portal/index.html" ]] || die "Cloned repo missing portal/index.html"
    [[ -f "${tmp_dir}/index.html" ]] || die "Cloned repo missing root index.html"
    mkdir -p "$(dirname "$APP_DIR")"
    if [[ -d "$APP_DIR" ]]; then
      mv "$APP_DIR" "${APP_DIR}.bak.$(date +%s)"
    fi
    mv "$tmp_dir" "$APP_DIR"
    trap - RETURN
  fi

  [[ -f "${APP_DIR}/portal/index.html" ]] || die "Missing ${APP_DIR}/portal/index.html"
  [[ -f "${APP_DIR}/exports/JAM2027_Physics_Core_QBank_224_Solved.pdf" ]] || warn "Core QBank PDF not found in exports/"

  chown -R "root:${WEB_GROUP}" "$APP_DIR"
  find "$APP_DIR" -type d -exec chmod 750 {} +
  find "$APP_DIR" -type f -exec chmod 640 {} +
  [[ -d "${APP_DIR}/.git" ]] && chmod -R go-rwx "${APP_DIR}/.git"
}

deploy_repo

# 3. Install `jam-update` helper
log "Installing /usr/local/bin/jam-update helper..."
cat <<EOF > /usr/local/bin/jam-update
#!/usr/bin/env bash
set -euo pipefail
git -C "${APP_DIR}" config core.fileMode false
git -C "${APP_DIR}" fetch --depth=1 origin "${BRANCH}"
git -C "${APP_DIR}" checkout -f -B "${BRANCH}" "origin/${BRANCH}"
git -C "${APP_DIR}" clean -fd
chown -R root:${WEB_GROUP} "${APP_DIR}"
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

# 5. Configure ONLY this domain's isolated file (preserving existing sites!)
if [[ "$SERVER" == "caddy" ]]; then
  mkdir -p "$CADDY_SITES_DIR" "$LOG_DIR"
  chown caddy:caddy "$LOG_DIR"
  chmod 750 "$LOG_DIR"

  site_file="${CADDY_SITES_DIR}/${DOMAIN}.caddy"
  tmp_site="$(mktemp)"
  render_caddy_site > "$tmp_site"
  caddy fmt --overwrite "$tmp_site" >/dev/null

  # Back up existing main Caddyfile, NEVER overwrite existing domain blocks
  if [[ -f "$CADDYFILE" ]]; then
    cp "$CADDYFILE" "${CADDYFILE}.bak.$(date +%s)"
    # Warn if this exact domain already appears inline in main Caddyfile
    domain_re="${DOMAIN//./\\.}"
    if grep -Eq "^[[:space:]]*${domain_re}[[:space:]]*\{" "$CADDYFILE"; then
      warn "${DOMAIN} already has a block inside ${CADDYFILE} — remove that duplicate block if caddy validate reports an address conflict."
    fi
    if ! grep -Eq '^[[:space:]]*import[[:space:]]+/etc/caddy/sites/\*\.caddy' "$CADDYFILE"; then
      log "Appending 'import /etc/caddy/sites/*.caddy' to ${CADDYFILE} (existing sites preserved)..."
      printf '\n# Per-site modular configs\nimport /etc/caddy/sites/*.caddy\n' >> "$CADDYFILE"
    fi
  else
    log "Creating initial ${CADDYFILE} with modular sites import..."
    {
      if [[ -n "$EMAIL" ]]; then
        printf '{\n    email %s\n}\n\n' "$EMAIL"
      fi
      printf 'import /etc/caddy/sites/*.caddy\n'
    } > "$CADDYFILE"
  fi

  install -m 644 "$tmp_site" "$site_file"
  rm -f "$tmp_site"

  log "Validating combined Caddyfile..."
  if ! caddy validate --config "$CADDYFILE" --adapter caddyfile >/dev/null; then
    rm -f "$site_file"
    die "Caddy validation failed — removed ${site_file} cleanly so existing sites are unaffected."
  fi

  systemctl enable caddy >/dev/null
  if systemctl is-active --quiet caddy; then
    systemctl reload caddy
  else
    systemctl restart caddy
  fi
  sleep 2
  systemctl is-active --quiet caddy || { journalctl -u caddy -n 40 --no-pager; die "Caddy failed to start!"; }

else
  # Isolated Nginx vhost
  avail="/etc/nginx/sites-available/${DOMAIN}.conf"
  enabled="/etc/nginx/sites-enabled/${DOMAIN}.conf"
  mkdir -p /etc/nginx/sites-available /etc/nginx/sites-enabled /var/log/nginx

  render_nginx_site > "$avail"
  ln -sf "$avail" "$enabled"

  log "Validating combined Nginx config..."
  if ! nginx -t; then
    rm -f "$enabled" "$avail"
    die "nginx -t failed — removed ${avail} cleanly so existing sites are unaffected."
  fi

  systemctl enable nginx >/dev/null
  systemctl reload nginx
fi

# 6. Configure UFW safely (preserve SSH + allow 80/443)
log "Ensuring UFW allows SSH, 80/tcp, 443/tcp, 443/udp..."
SSH_PORT="22"
if [[ -n "${SSH_CONNECTION:-}" ]]; then
  SSH_PORT="$(awk '{print $4}' <<< "$SSH_CONNECTION")"
fi
ufw allow "${SSH_PORT}/tcp" comment 'SSH' >/dev/null
ufw allow OpenSSH >/dev/null 2>&1 || true
ufw allow 80/tcp comment 'HTTP (ACME + redirect)' >/dev/null
ufw allow 443/tcp comment 'HTTPS' >/dev/null
ufw allow 443/udp comment 'HTTP/3 (QUIC)' >/dev/null
if ! ufw status | grep -q "Status: active"; then
  ufw --force enable >/dev/null
fi

# 7. DNS check & optional Certbot (Nginx mode)
PUBLIC_IP="$(curl -fsS --max-time 5 https://api.ipify.org 2>/dev/null || curl -fsS --max-time 5 https://ifconfig.me 2>/dev/null || echo 'unknown')"
RESOLVED_IPS="$(dig +short A "$DOMAIN" | tr '\n' ' ' || true)"

if [[ "$SERVER" == "nginx" ]]; then
  if [[ "$PUBLIC_IP" != "unknown" && "$RESOLVED_IPS" == *"$PUBLIC_IP"* ]]; then
    cert_args=(-d "$DOMAIN" --nginx --non-interactive --agree-tos --redirect)
    if [[ "$ENABLE_WWW" -eq 1 && "$DOMAIN" != www.* ]]; then
      cert_args+=(-d "www.${DOMAIN}")
    fi
    if [[ -n "$EMAIL" ]]; then
      cert_args+=(--email "$EMAIL")
    else
      cert_args+=(--register-unsafely-without-email)
    fi
    log "Requesting Let's Encrypt certificate via certbot for ${DOMAIN}..."
    certbot "${cert_args[@]}" || warn "Certbot failed — check DNS/firewall and re-run certbot manually."
  else
    warn "Skipping certbot because ${DOMAIN} does not yet resolve to ${PUBLIC_IP}."
    warn "Once DNS propagates, run: sudo certbot --nginx -d ${DOMAIN} --redirect"
  fi
fi

log "Deploy complete! (mode: ${SERVER})"
echo ""
echo "  Site URL     : https://${DOMAIN}/"
echo "  Install dir  : ${APP_DIR}"
echo "  Site config  : $([[ "$SERVER" == "caddy" ]] && echo "${CADDY_SITES_DIR}/${DOMAIN}.caddy" || echo "/etc/nginx/sites-available/${DOMAIN}.conf")"
echo "  Commit       : $(git -C "$APP_DIR" rev-parse --short HEAD)"
echo "  VPS IPv4     : ${PUBLIC_IP}"
echo "  DNS A record : ${RESOLVED_IPS:-<none found yet>}"
echo "  Update cmd   : sudo jam-update"
echo ""

if [[ "$PUBLIC_IP" != "unknown" && "$RESOLVED_IPS" != *"$PUBLIC_IP"* ]]; then
  warn "DNS for ${DOMAIN} does not yet point to ${PUBLIC_IP}."
  warn "Add an A record (${DOMAIN} -> ${PUBLIC_IP}) at your DNS provider."
else
  log "Checking live HTTPS endpoint..."
  curl -fsSIL --max-time 15 "https://${DOMAIN}/portal/index.html" | head -n 1 || warn "HTTPS check pending — check logs."
  CODE="$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "https://${DOMAIN}/.git/config" || echo 'err')"
  log ".git/config returned HTTP ${CODE} (expected 404)."
fi
