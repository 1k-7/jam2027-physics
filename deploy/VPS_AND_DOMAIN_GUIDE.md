# Deploying IIT JAM 2027 Physics on a VPS with a Custom Domain

Recommended stack: **Ubuntu 22.04 / 24.04 VPS** (1 vCPU / 1 GB RAM is plenty — it's pure static files) + **Caddy** (automatic Let's Encrypt HTTPS, renewal, HTTP/3, zstd/gzip compression).

---

## Step 1 — Get your VPS public IP
SSH into your VPS:
```bash
ssh root@YOUR_SERVER_IP
# or if using a sudo user:
ssh ubuntu@YOUR_SERVER_IP
```
Check its public IPv4 (and IPv6 if enabled):
```bash
curl -4 -fsS https://api.ipify.org; echo
curl -6 -fsS https://api64.ipify.org 2>/dev/null; echo
```
Keep this IP handy for Step 2.

---

## Step 2 — Configure your domain's DNS records
Open your registrar/DNS provider (Cloudflare, Namecheap, GoDaddy, Porkbun, Route 53, Hostinger, etc.) and add:

### Option A: Subdomain (recommended — e.g., `physics.yourdomain.com`)
| Type | Name / Host | Value / Content | TTL |
|---|---|---|---|
| `A` | `physics` | `YOUR_VPS_IPV4` | Auto / `300` |
| `AAAA` *(optional)* | `physics` | `YOUR_VPS_IPV6` | Auto / `300` |

### Option B: Root / apex domain (e.g., `yourdomain.com`)
| Type | Name / Host | Value / Content | TTL |
|---|---|---|---|
| `A` | `@` | `YOUR_VPS_IPV4` | Auto / `300` |
| `AAAA` *(optional)* | `@` | `YOUR_VPS_IPV6` | Auto / `300` |
| `CNAME` *(optional)* | `www` | `yourdomain.com` | Auto / `300` |

> **If using Cloudflare:**
> - **Best for initial cert issue:** Set the proxy toggle to **DNS only (grey cloud)** while running the deploy script so Let's Encrypt HTTP-01 succeeds immediately.
> - **If you turn on Orange Cloud (Proxied) afterwards:** Go to **SSL/TLS → Overview** and set mode to **Full (strict)** — never *Flexible* (causes redirect loops).

---

## Step 3 — Verify DNS propagation
Run from your laptop or VPS before deploying:
```bash
dig +short A physics.yourdomain.com
# If using apex + www:
dig +short A yourdomain.com
dig +short CNAME www.yourdomain.com
```
Wait until the output matches `YOUR_VPS_IPV4` (usually 1–10 minutes; up to a few hours if changing nameservers).

You can also verify against Cloudflare's and Google's public resolvers directly:
```bash
dig @1.1.1.1 +short A physics.yourdomain.com
dig @8.8.8.8 +short A physics.yourdomain.com
```

---

## Step 4 — Run the one-command VPS deploy script
On the VPS, run:

**For a subdomain (`physics.yourdomain.com`):**
```bash
curl -fsSL https://raw.githubusercontent.com/1k-7/jam2027-physics/main/deploy/vps_deploy.sh \
  | sudo bash -s -- --domain physics.yourdomain.com --email you@example.com
```

**For a root domain + `www` redirect + daily auto-updates:**
```bash
curl -fsSL https://raw.githubusercontent.com/1k-7/jam2027-physics/main/deploy/vps_deploy.sh \
  | sudo bash -s -- --domain yourdomain.com --www --email you@example.com --auto-update
```

**Preview generated config without touching the server (`--dry-run`):**
```bash
curl -fsSL https://raw.githubusercontent.com/1k-7/jam2027-physics/main/deploy/vps_deploy.sh \
  | bash -s -- --domain physics.yourdomain.com --dry-run
```

What the script configures automatically:
1. Installs `caddy`, `git`, `curl`, `ufw`, `dnsutils` (official Caddy apt repo).
2. Clones `1k-7/jam2027-physics` into `/srv/jam2027-physics` with read-only permissions for `caddy` and `chmod go-rwx .git`.
3. Writes `/etc/caddy/Caddyfile` with automatic Let's Encrypt HTTPS, `zstd`/`gzip`, HSTS + security headers, proper cache TTLs, `Content-Disposition: attachment` for PDFs/ZIPs, and `404` blocks on dotfiles (`/.git*`), `/scripts/*`, and `/deploy/*`.
4. Validates the Caddyfile with `caddy validate` before reloading.
5. Enables `ufw` allowing SSH (detects your active SSH port automatically so you aren't locked out), `80/tcp`, `443/tcp`, and `443/udp` (HTTP/3).
6. Installs `/usr/local/bin/jam-update` (and optional daily `jam-update.timer` if `--auto-update` is passed).

---

## Step 5 — Post-deploy verification
Run these checks to confirm everything is healthy:
```bash
# 1. Service & firewall status
sudo systemctl status caddy --no-pager
sudo ufw status

# 2. HTTPS & security headers
curl -fsSIL https://physics.yourdomain.com/portal/index.html

# 3. Confirm internal files are blocked (MUST be 404)
curl -s -o /dev/null -w '%{http_code}\n' https://physics.yourdomain.com/.git/config
curl -s -o /dev/null -w '%{http_code}\n' https://physics.yourdomain.com/scripts/build_all.py

# 4. Confirm PDF download header
curl -fsSIL https://physics.yourdomain.com/exports/JAM2027_Physics_Formula_Vault.pdf | grep -iE 'http/|content-type|content-disposition'

# 5. Live TLS certificate expiry
echo | openssl s_client -servername physics.yourdomain.com -connect physics.yourdomain.com:443 2>/dev/null | openssl x509 -noout -dates
```

---

## Day-2 Operations

| Task | Command |
|---|---|
| **Pull latest site update** | `sudo jam-update` |
| **Check Caddy logs / cert renewal** | `sudo journalctl -u caddy -n 100 --no-pager` |
| **Follow live HTTP access logs** | `sudo tail -f /var/log/caddy/jam2027-access.log` |
| **Check auto-update timer** | `systemctl list-timers jam-update.timer` |
| **Edit & safely reload Caddyfile** | `sudo nano /etc/caddy/Caddyfile && sudo caddy validate --config /etc/caddy/Caddyfile && sudo systemctl reload caddy` |
| **Rollback to a previous commit** | `sudo git -C /srv/jam2027-physics log --oneline -5` then `sudo git -C /srv/jam2027-physics checkout <sha>` |

### Common Gotchas
- **Cloud provider security group:** Make sure ports **80/TCP**, **443/TCP**, and **443/UDP** are open in your VPS provider's *cloud firewall* panel too (AWS Security Group, Oracle Cloud VCN Security List, GCP VPC Firewall, Hetzner/DigitalOcean Firewall).
- **Certificate issuance failing:** Check `sudo journalctl -u caddy -n 50 --no-pager`. 99% of the time it's either DNS not pointing at the VPS yet, port 80 blocked by the cloud firewall, or Cloudflare SSL set to *Flexible*.
- **Apex + `www` redirect:** Ensure BOTH `yourdomain.com` (`A`) and `www.yourdomain.com` (`CNAME` or `A`) point to your VPS before passing `--www`.

---

## Already Hosting Another Domain on the Same VPS?
One VPS can easily host dozens of domains on the same IP — the reverse proxy routes traffic by the `Host` header (SNI for HTTPS). `vps_deploy.sh` is **multi-domain safe** by default:

1. **Another site is already on Caddy:**
   - The script **never overwrites** `/etc/caddy/Caddyfile`.
   - It creates an isolated `/etc/caddy/sites/physics.yourdomain.com.caddy` and appends `import /etc/caddy/sites/*.caddy` (backing up your original `Caddyfile` first). If `caddy validate` fails, it deletes the new file and leaves your existing sites untouched.
2. **Another site is already on Nginx:**
   - With `--server auto` (default) or `--server nginx`, it detects Nginx, creates an isolated `/etc/nginx/sites-available/physics.yourdomain.com.conf`, runs `nginx -t` (auto-removes on failure), reloads gracefully, and runs `certbot --nginx` **only** for the new domain.
3. **Another site is on Apache:**
   - The script stops safely instead of fighting for port 80/443. Clone into `/srv/jam2027-physics` and add a `<VirtualHost *:80>` pointing `DocumentRoot /srv/jam2027-physics`, then run `sudo certbot --apache -d physics.yourdomain.com`.
4. **Same existing domain on a subpath (e.g., `existing.com/jam/`):**
   - Just add a `handle_path /jam/* { root * /srv/jam2027-physics; file_server }` block (Caddy) or `location /jam/ { alias /srv/jam2027-physics/; }` (Nginx) inside your existing site config — no extra DNS or TLS cert needed!

