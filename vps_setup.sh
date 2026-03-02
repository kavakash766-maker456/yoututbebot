#!/bin/bash

# Instagram to YouTube Bot - Ubuntu VPS Setup
# Run this script as root on a fresh Ubuntu VPS
# Example: sudo bash vps_setup.sh

set -e

echo "=========================================="
echo "Instagram to YouTube Bot - VPS Setup"
echo "=========================================="
echo ""

# Check if running as root
if [[ $EUID -ne 0 ]]; then
   echo "❌ This script must be run as root (use sudo)"
   exit 1
fi

echo "✓ Running as root"
echo ""

# Update system
echo "📦 Updating system packages..."
apt-get update > /dev/null 2>&1
apt-get upgrade -y > /dev/null 2>&1
echo "✓ System updated"
echo ""

# Install Python and dependencies
echo "🐍 Installing Python 3..."
apt-get install -y python3 python3-pip > /dev/null 2>&1
echo "✓ Python 3 installed: $(python3 --version)"
echo ""

# Install ffmpeg (needed by instaloader)
echo "🎥 Installing ffmpeg..."
apt-get install -y ffmpeg > /dev/null 2>&1
echo "✓ ffmpeg installed"
echo ""

# Install git (recommended)
echo "📚 Installing git..."
apt-get install -y git > /dev/null 2>&1
echo "✓ git installed"
echo ""

# Install screen (for background sessions)
echo "🖥️  Installing screen..."
apt-get install -y screen > /dev/null 2>&1
echo "✓ screen installed (run bot in background with: screen -S bot bash)"
echo ""

# Create bot directory
BOT_DIR="/root/instagram-youtube-bot"
if [ ! -d "$BOT_DIR" ]; then
    echo "📁 Creating bot directory: $BOT_DIR"
    mkdir -p "$BOT_DIR"
    echo "✓ Bot directory created"
else
    echo "✓ Bot directory already exists: $BOT_DIR"
fi
echo ""

# Change to bot directory
cd "$BOT_DIR"

# Download files if not already present
echo "📥 Checking for bot files..."
if [ ! -f "bot.py" ]; then
    echo "Downloading bot files from repository..."
    # You would download files here
    # For now, assume they're already in place
    echo "⚠️  Please copy bot files to: $BOT_DIR"
fi
echo ""

# Install Python dependencies
echo "📦 Installing Python dependencies..."
if [ -f "requirements.txt" ]; then
    pip3 install -q -r requirements.txt
    echo "✓ Python dependencies installed"
else
    echo "⚠️  requirements.txt not found, skipping pip install"
fi
echo ""

# Create systemd service
echo "🔧 Creating systemd service..."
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
echo "✓ Systemd service created"
echo ""

# Create directory structure
echo "📂 Creating subdirectories..."
mkdir -p "$BOT_DIR/logs"
mkdir -p "$BOT_DIR/credentials"
echo "✓ Subdirectories created"
echo ""

# Set permissions
echo "🔐 Setting file permissions..."
chmod 755 "$BOT_DIR"
chmod 755 "$BOT_DIR"/bot.py 2>/dev/null || true
chmod 755 "$BOT_DIR"/run_bot.sh 2>/dev/null || true
echo "✓ File permissions set"
echo ""

# Create .env file from example
if [ ! -f "$BOT_DIR/.env" ] && [ -f "$BOT_DIR/.env.example" ]; then
    echo "📝 Creating .env file from template..."
    cp "$BOT_DIR/.env.example" "$BOT_DIR/.env"
    echo "✓ .env file created (edit with: nano $BOT_DIR/.env)"
fi
echo ""

# Summary
echo "=========================================="
echo "✅ VPS Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo ""
echo "1️⃣  Copy your YouTube credentials:"
echo "   scp client_secret.json root@your-vps:/root/instagram-youtube-bot/"
echo ""
echo "2️⃣  Configure the bot:"
echo "   nano /root/instagram-youtube-bot/.env"
echo "   (or nano /root/instagram-youtube-bot/bot.py)"
echo ""
echo "3️⃣  Run the test to verify setup:"
echo "   cd /root/instagram-youtube-bot"
echo "   python3 test_setup.py"
echo ""
echo "4️⃣  Start the bot - Choose ONE:"
echo ""
echo "   Option A: Run in foreground (testing):"
echo "   cd /root/instagram-youtube-bot && python3 bot.py"
echo ""
echo "   Option B: Run in screen session (background):"
echo "   screen -S bot"
echo "   cd /root/instagram-youtube-bot && python3 bot.py"
echo "   (Press Ctrl+A then D to detach)"
echo ""
echo "   Option C: Run as systemd service (recommended):"
echo "   systemctl start instagram-youtube-bot"
echo "   systemctl enable instagram-youtube-bot  # auto-start on reboot"
echo ""
echo "Useful commands:"
echo "   systemctl status instagram-youtube-bot      # Check status"
echo "   systemctl logs -u instagram-youtube-bot -f  # View logs"
echo "   systemctl stop instagram-youtube-bot        # Stop service"
echo "   screen -ls                                  # List screen sessions"
echo "   screen -r bot                               # Reattach to bot session"
echo ""
echo "Configuration file:"
echo "   /root/instagram-youtube-bot/.env"
echo ""
echo "Log file:"
echo "   /root/instagram-youtube-bot/bot.log"
echo ""
echo "=========================================="
