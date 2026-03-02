# VPS Quick Start Guide

**Fast setup for Ubuntu VPS as root user (5-10 minutes)**

## Prerequisites

- Ubuntu 20.04+ VPS with SSH access
- Root access
- Stable internet connection

## ⚡ One-Command Setup

```bash
# SSH into your VPS as root
ssh root@your_vps_ip

# Download and run setup
git clone <your-repo> /root/instagram-youtube-bot
cd /root/instagram-youtube-bot
bash vps_setup.sh
```

The script installs everything automatically.

## Manual Quick Setup

```bash
# 1. SSH in as root
ssh root@your_vps_ip

# 2. Update system
apt-get update && apt-get upgrade -y

# 3. Install dependencies
apt-get install -y python3 python3-pip ffmpeg git

# 4. Create bot directory
mkdir -p /root/instagram-youtube-bot
cd /root/instagram-youtube-bot

# 5. Copy all bot files to this directory
# (Use SCP from your machine)
scp -r ./* root@your_vps_ip:/root/instagram-youtube-bot/

# 6. Install Python packages
pip3 install -q -r requirements.txt

# 7. Done!
```

## Configuration (After Setup)

### Step 1: Add YouTube Credentials

```bash
# Copy your client_secret.json to VPS
scp client_secret.json root@your_vps_ip:/root/instagram-youtube-bot/

# Or create it manually
nano /root/instagram-youtube-bot/client_secret.json
# (paste your JSON)
```

### Step 2: Set Instagram Username

**Option A: Using .env file (Recommended)**
```bash
nano /root/instagram-youtube-bot/.env
# Change: INSTAGRAM_USERNAME=your_instagram_username
# Save: Ctrl+X, Y, Enter
```

**Option B: Edit bot.py directly**
```bash
nano /root/instagram-youtube-bot/bot.py
# Find the main() function around line 200
# Change: INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME', 'your_instagram_username')
# Save: Ctrl+X, Y, Enter
```

### Step 3: Verify Setup

```bash
cd /root/instagram-youtube-bot
python3 test_setup.py
```

All tests should pass ✓

## Launching the Bot

### Option 1: Systemd Service (Recommended - Auto-runs forever)

```bash
# Start the bot service
systemctl start instagram-youtube-bot

# Enable auto-start on reboot
systemctl enable instagram-youtube-bot

# Check if running
systemctl status instagram-youtube-bot

# View logs
journalctl -u instagram-youtube-bot -f
```

### Option 2: Screen Session (Development)

```bash
# Create screen session
screen -S bot

# Run bot
cd /root/instagram-youtube-bot && python3 bot.py

# Detach (leave running)
# Press: Ctrl+A, then D

# Reattach later
screen -r bot

# Stop
# Press: Ctrl+C in the screen session
```

### Option 3: Direct (Testing Only)

```bash
cd /root/instagram-youtube-bot
python3 bot.py
```

## ✅ Verify It's Working

```bash
# Check if service is running
systemctl status instagram-youtube-bot

# View recent activity
journalctl -u instagram-youtube-bot -n 20

# Check uploads
python3 /root/instagram-youtube-bot/manage_bot.py status
```

You should see activity logs and upload history.

## 🛑 Stopping the Bot

```bash
# If using systemd
systemctl stop instagram-youtube-bot

# If using screen
screen -r bot
# Then press Ctrl+C
```

## 📊 Monitoring

### Check Bot Status Anytime

```bash
python3 /root/instagram-youtube-bot/manage_bot.py status
```

### View Upload History

```bash
python3 /root/instagram-youtube-bot/manage_bot.py history
```

### Check Recent Logs

```bash
journalctl -u instagram-youtube-bot -n 50
# or
tail -20 /root/instagram-youtube-bot/bot.log
```

### Monitor Live

```bash
journalctl -u instagram-youtube-bot -f
```

## 🔧 Common Commands

```bash
# Start bot
systemctl start instagram-youtube-bot

# Stop bot
systemctl stop instagram-youtube-bot

# Restart bot
systemctl restart instagram-youtube-bot

# Check status
systemctl status instagram-youtube-bot

# View logs (live)
journalctl -u instagram-youtube-bot -f

# View logs (last 50 lines)
journalctl -u instagram-youtube-bot -n 50

# Reset authentication
rm /root/instagram-youtube-bot/token.pickle
systemctl restart instagram-youtube-bot
```

## 🐛 Troubleshooting

### Bot won't start

```bash
# Check service status
systemctl status instagram-youtube-bot

# Check logs
journalctl -u instagram-youtube-bot -n 100

# Try running manually
cd /root/instagram-youtube-bot && python3 bot.py
# (You'll see errors directly)
```

### "ModuleNotFoundError"

```bash
pip3 install -r /root/instagram-youtube-bot/requirements.txt
```

### "client_secret.json not found"

```bash
# Make sure file is in the right place
ls -la /root/instagram-youtube-bot/client_secret.json

# And has correct permissions
chmod 600 /root/instagram-youtube-bot/client_secret.json
```

### YouTube authentication failed

```bash
# Delete old token and re-authenticate
rm /root/instagram-youtube-bot/token.pickle

# Restart bot (will prompt for auth)
systemctl restart instagram-youtube-bot

# Check logs
journalctl -u instagram-youtube-bot -f
```

### "Cannot find videos"

```bash
# Verify Instagram username is public and correct
cd /root/instagram-youtube-bot
python3 -c "
import instaloader
loader = instaloader.Instaloader()
profile = instaloader.Profile.from_username(loader.context, 'your_username')
print(f'Account: {profile.username}')
print(f'Private: {profile.is_private}')
"
```

## 📚 More Help

For detailed information, see:
- [UBUNTU_VPS_GUIDE.md](UBUNTU_VPS_GUIDE.md) - Complete VPS guide
- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Detailed setup
- [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md) - YouTube API help

## 🎉 You're Done!

Your bot is now:
- ✅ Installed on VPS
- ✅ Configured with Instagram & YouTube
- ✅ Running 24/7
- ✅ Uploading videos every 30 minutes
- ✅ Auto-starting on reboot

The bot will automatically:
1. Download latest Instagram videos
2. Upload to YouTube
3. Track uploads (no duplicates)
4. Keep running even if you close SSH

Success! 🚀
