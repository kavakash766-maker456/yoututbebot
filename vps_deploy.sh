#!/bin/bash

# Instagram to YouTube Bot - VPS Quick Deploy
# One-command deployment for Ubuntu VPS
# Usage: bash -c "$(curl -fsSL https://your-domain/deploy.sh)"

set -e

echo "Installing Instagram to YouTube Bot on Ubuntu VPS..."

# Check if root
if [[ $EUID -ne 0 ]]; then
   echo "ERROR: This must be run as root"
   exit 1
fi

# Create bot directory
BOT_DIR="/root/instagram-youtube-bot"
mkdir -p "$BOT_DIR"
cd "$BOT_DIR"

# System dependencies
apt-get update -qq
apt-get install -y python3 python3-pip ffmpeg git screen > /dev/null 2>&1

# Download bot files from repository
# (You would replace this with your actual repo URL)
# git clone <your-repo> /tmp/bot-source
# cp /tmp/bot-source/* "$BOT_DIR/"

# Or manually create key files
echo "⏳ Setting up bot files..."

# For now, assume files are in /tmp or current directory
# Users will need to copy files first

if [ ! -f "$BOT_DIR/bot.py" ]; then
    echo "ERROR: Bot files not found in $BOT_DIR"
    echo "Please copy bot files first:"
    echo "  scp -r ./* root@your-vps:/root/instagram-youtube-bot/"
    exit 1
fi

# Install Python dependencies
echo "📦 Installing dependencies..."
pip3 install -q -r "$BOT_DIR/requirements.txt"

# Create service file
cat > /etc/systemd/system/instagram-youtube-bot.service << 'EOF'
[Unit]
Description=Instagram to YouTube Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/instagram-youtube-bot
ExecStart=/usr/bin/python3 /root/instagram-youtube-bot/bot.py
Restart=always
RestartSec=60
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload

# Create subdirectories
mkdir -p "$BOT_DIR/logs"
mkdir -p "$BOT_DIR/credentials"

# Set permissions
chmod 755 "$BOT_DIR"
chmod -R 755 "$BOT_DIR"/*.py 2>/dev/null || true
chmod 600 "$BOT_DIR/client_secret.json" 2>/dev/null || true
chmod 600 "$BOT_DIR/.env" 2>/dev/null || true

echo ""
echo "✅ Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Copy YouTube credentials:"
echo "   scp client_secret.json root@your-vps:/root/instagram-youtube-bot/"
echo ""
echo "2. Configure Instagram username:"
echo "   nano /root/instagram-youtube-bot/.env"
echo ""
echo "3. Start the bot:"
echo "   systemctl start instagram-youtube-bot"
echo ""
echo "4. Monitor logs:"
echo "   journalctl -u instagram-youtube-bot -f"
