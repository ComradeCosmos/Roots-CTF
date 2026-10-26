#!/bin/bash
# ==============================================================================
# FlagFall CTF - Automated DuckDNS + Nginx + Free SSL + CTFd Deployment Script
# Supports: Ubuntu 22.04 / 24.04 LTS, Debian 11 / 12 on Oracle Cloud (OCI)
# Domain: flagfallctf.duckdns.org
# ==============================================================================

set -e

DOMAIN="flagfallctf.duckdns.org"
DUCKDNS_SUBDOMAIN="flagfallctf"

echo "===================================================================="
echo "    FlagFall CTF: 100% Free Hosting with DuckDNS & Oracle Cloud     "
echo "===================================================================="
echo ""

# Prompt for DuckDNS Token if not passed as argument
if [ -z "$1" ]; then
    read -p "Enter your DuckDNS Token (from duckdns.org): " DUCKDNS_TOKEN
else
    DUCKDNS_TOKEN="$1"
fi

if [ -z "$DUCKDNS_TOKEN" ]; then
    echo "[-] Error: DuckDNS Token is required."
    exit 1
fi

echo "[*] Step 1: Updating DuckDNS IP for ${DUCKDNS_SUBDOMAIN}..."
UPDATE_RES=$(curl -s "https://www.duckdns.org/update?domains=${DUCKDNS_SUBDOMAIN}&token=${DUCKDNS_TOKEN}&ip=")
if [ "$UPDATE_RES" = "OK" ]; then
    echo "[+] DuckDNS successfully updated! ${DOMAIN} now points to this server."
else
    echo "[-] Warning: DuckDNS returned: ${UPDATE_RES}. Please check your token."
fi

# Set up automatic cron updater every 10 minutes
echo "[*] Step 2: Configuring automatic DuckDNS IP updater cron job..."
mkdir -p /root/duckdns
cat <<EOF > /root/duckdns/duck.sh
#!/bin/bash
curl -s "https://www.duckdns.org/update?domains=${DUCKDNS_SUBDOMAIN}&token=${DUCKDNS_TOKEN}&ip=" >/dev/null 2>&1
EOF
chmod 700 /root/duckdns/duck.sh
(crontab -l 2>/dev/null | grep -v "duck.sh" ; echo "*/10 * * * * /root/duckdns/duck.sh >/dev/null 2>&1") | crontab -
echo "[+] Cron job active (updates IP every 10 minutes)."

echo "[*] Step 3: Installing Docker, Docker Compose, Nginx, and Certbot..."
sudo apt update
sudo apt install -y git docker.io docker-compose-v2 nginx certbot python3-certbot-nginx curl ufw
sudo systemctl enable --now docker
sudo systemctl enable --now nginx

# Configure Firewall (UFW and IPTABLES)
echo "[*] Step 4: Configuring firewall for ports 80 and 443..."
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 22/tcp
sudo ufw --force enable || true
# In OCI, iptables sometimes blocks incoming traffic by default
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 80 -j ACCEPT || true
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 443 -j ACCEPT || true

echo "[*] Step 5: Configuring Nginx Reverse Proxy for ${DOMAIN}..."
sudo tee /etc/nginx/sites-available/${DOMAIN} > /dev/null << 'EOF'
server {
    listen 80;
    server_name flagfallctf.duckdns.org;

    client_max_body_size 50M;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 90;
    }
}
EOF

sudo ln -sf /etc/nginx/sites-available/${DOMAIN} /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
echo "[+] Nginx reverse proxy configured."

echo "[*] Step 6: Starting CTFd via Docker Compose..."
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -d "$SCRIPT_DIR/CTFd" ]; then
    cd "$SCRIPT_DIR/CTFd"
else
    cd "$SCRIPT_DIR"
fi

if [ -f "docker-compose.yml" ]; then
    sudo docker compose up -d
else
    echo "[-] Warning: docker-compose.yml not found. Please ensure you are inside the repo."
fi

echo "[*] Step 7: Requesting Free Let's Encrypt SSL (HTTPS)..."
read -p "Enter your email for SSL certificate renewal notices: " USER_EMAIL
if [ -n "$USER_EMAIL" ]; then
    sudo certbot --nginx -d ${DOMAIN} --non-interactive --agree-tos -m ${USER_EMAIL} --redirect || {
        echo "[-] Note: Certbot may take a minute if DNS hasn't propagated. You can run 'sudo certbot --nginx -d ${DOMAIN}' later."
    }
else
    sudo certbot --nginx -d ${DOMAIN} --non-interactive --agree-tos --register-unsafely-without-email --redirect || true
fi

echo ""
echo "===================================================================="
echo "    [+] DEPLOYMENT COMPLETE!                                        "
echo "    Your CTF is now live at: https://${DOMAIN}                     "
echo "===================================================================="
