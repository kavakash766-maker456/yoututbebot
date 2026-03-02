# Ubuntu VPS Deployment Guide

Complete guide for deploying the Instagram to YouTube Bot on an Ubuntu VPS as root user.

## System Requirements

- **OS**: Ubuntu 20.04 LTS or newer
- **Python**: 3.8+ (typically pre-installed)
- **RAM**: 512MB minimum, 1GB recommended
- **Disk**: 2GB free for temporary video storage
- **Network**: Stable internet connection

## 🚀 Quick Setup (5 Minutes)

### Step 1: SSH into Your VPS

```bash
ssh root@your_vps_ip
```

### Step 2: Download and Run Setup Script

```bash
# Option A: Download from git (if you have the repo)
git clone <repo-url> /root/instagram-youtube-bot
cd /root/instagram-youtube-bot
bash vps_setup.sh

# Option B: Manual setup (create directory first)
mkdir -p /root/instagram-youtube-bot
cd /root/instagram-youtube-bot
# Copy all bot files here
bash vps_setup.sh
```

The script will:
- ✓ Update system packages
- ✓ Install Python 3 and pip
- ✓ Install ffmpeg (required for video processing)
- ✓ Install git and screen
- ✓ Install Python dependencies
- ✓ Create systemd service
- ✓ Set up directory structure

### Step 3: Add YouTube Credentials

Upload your `client_secret.json` file:

```bash
# From your local machine:
scp client_secret.json root@your_vps_ip:/root/instagram-youtube-bot/

# Or create it on the VPS:
# nano /root/instagram-youtube-bot/client_secret.json
# (paste your JSON content)
```

### Step 4: Configure Instagram Username

```bash
# Edit .env file
nano /root/instagram-youtube-bot/.env

# Or directly edit bot.py
nano /root/instagram-youtube-bot/bot.py
# Change: INSTAGRAM_USERNAME = 'target_username'
```

### Step 5: Verify Setup

```bash
cd /root/instagram-youtube-bot
python3 test_setup.py
```

### Step 6: Start the Bot

**Option A: Systemd Service (Recommended)**
```bash
# Start service
systemctl start instagram-youtube-bot

# Enable auto-start on reboot
systemctl enable instagram-youtube-bot

# Check status
systemctl status instagram-youtube-bot

# View logs
journalctl -u instagram-youtube-bot -f
```

**Option B: Screen Session (Development)**
```bash
# Create new screen session
screen -S bot

# Run the bot
cd /root/instagram-youtube-bot && python3 bot.py

# Detach (Ctrl+A, then D)
# Reattach later with: screen -r bot
```

**Option C: Direct Foreground (Testing)**
```bash
cd /root/instagram-youtube-bot
python3 bot.py
```

---

## 📋 Detailed Setup Guide

### Installation Structure

```
/root/instagram-youtube-bot/
├── bot.py                    # Main bot
├── instagram_handler.py      # Instagram download
├── youtube_handler.py        # YouTube upload
├── tracker.py                # Upload tracking
├── config.py                 # Configuration
├── requirements.txt          # Dependencies
├── .env                       # Environment variables (create)
├── client_secret.json        # YouTube API (create)
├── test_setup.py             # Setup verification
├── manage_bot.py             # Bot management
├── vps_setup.sh              # This setup script
├── logs/                      # Created by setup script
├── credentials/              # For credential files
├── instagram_videos/         # Temp downloads (auto-created)
└── bot.log                    # Log file (auto-created)
```

### Manual Setup (If not using script)

```bash
# 1. Update system
sudo apt-get update
sudo apt-get upgrade -y

# 2. Install dependencies
sudo apt-get install -y python3 python3-pip ffmpeg git screen

# 3. Create directory
mkdir -p /root/instagram-youtube-bot
cd /root/instagram-youtube-bot

# 4. Copy bot files (from your machine or git)
# scp bot.py ... from local machine
# or git clone

# 5. Install Python packages
pip3 install -r requirements.txt

# 6. Add credentials
# Copy client_secret.json to this directory

# 7. Configure
nano .env
# or
nano bot.py
```

---

## 🎮 Managing the Bot

### Using Systemd Service

```bash
# Start
systemctl start instagram-youtube-bot

# Stop
systemctl stop instagram-youtube-bot

# Restart
systemctl restart instagram-youtube-bot

# Check status
systemctl status instagram-youtube-bot

# View logs (last 50 lines)
journalctl -u instagram-youtube-bot -n 50

# Follow logs (live)
journalctl -u instagram-youtube-bot -f

# Enable auto-start on reboot
systemctl enable instagram-youtube-bot

# Disable auto-start
systemctl disable instagram-youtube-bot

# View detailed service info
systemctl show instagram-youtube-bot
```

### Using Screen Sessions

```bash
# Create new screen session
screen -S bot

# Run bot
cd /root/instagram-youtube-bot && python3 bot.py

# Detach from screen (leave running)
# Press: Ctrl+A, then D

# List running screens
screen -ls

# Reattach to running screen
screen -r bot

# Kill a screen session
screen -X -S bot quit
```

### Bot Management Commands

```bash
# Check bot status
python3 /root/instagram-youtube-bot/manage_bot.py status

# View upload history
python3 /root/instagram-youtube-bot/manage_bot.py history

# View recent logs
python3 /root/instagram-youtube-bot/manage_bot.py logs

# Reset YouTube authentication
python3 /root/instagram-youtube-bot/manage_bot.py reset-auth

# Clean temporary files
python3 /root/instagram-youtube-bot/manage_bot.py cleanup
```

---

## 🔐 Securing Your VPS

### File Permissions

```bash
# Set proper permissions (run as root)
chmod 755 /root/instagram-youtube-bot
chmod 755 /root/instagram-youtube-bot/*.py
chmod 600 /root/instagram-youtube-bot/client_secret.json
chmod 600 /root/instagram-youtube-bot/token.pickle
chmod 600 /root/instagram-youtube-bot/.env
```

### Protecting Credentials

⚠️ **IMPORTANT**: These files contain sensitive data:
- `client_secret.json` - YouTube API credentials
- `token.pickle` - YouTube authentication token
- `.env` - Configuration with credentials

```bash
# Never expose these files
# Set restrictive permissions (root only)
chmod 600 /root/instagram-youtube-bot/client_secret.json
chmod 600 /root/instagram-youtube-bot/token.pickle
chmod 600 /root/instagram-youtube-bot/.env

# Use .gitignore to prevent accidental commits
# (already included in project)
```

### Firewall Configuration

Since this bot only makes outbound connections, minimal firewall changes needed:

```bash
# If using UFW (Ubuntu Firewall)
ufw allow out to any port 443     # HTTPS (YouTube API)
ufw allow out to any port 80      # HTTP (Instagram)
ufw allow in ssh                   # Keep SSH open

# The bot doesn't need inbound rules
```

---

## 🐛 Troubleshooting

### "Connection refused" / "Cannot reach Instagram"

```bash
# Check internet connection
ping 8.8.8.8

# Check if Instagram is reachable
curl -I https://www.instagram.com

# Check if Google APIs are reachable
curl -I https://www.googleapis.com
```

### "ModuleNotFoundError: No module named 'X'"

```bash
# Reinstall Python dependencies
pip3 install -r /root/instagram-youtube-bot/requirements.txt

# Or reinstall specific module
pip3 install instaloader
```

### "Permission denied" errors

```bash
# Fix permissions
chmod -R 755 /root/instagram-youtube-bot
chmod 600 /root/instagram-youtube-bot/client_secret.json
chmod 600 /root/instagram-youtube-bot/token.pickle
```

### Bot not starting via systemd

```bash
# Check service status
systemctl status instagram-youtube-bot

# Check logs
journalctl -u instagram-youtube-bot -n 100

# Try running manually to see errors
cd /root/instagram-youtube-bot && python3 bot.py
```

### "YouTube authentication failed"

```bash
# Delete token and re-authenticate
rm /root/instagram-youtube-bot/token.pickle

# Restart bot
systemctl restart instagram-youtube-bot

# Watch logs
journalctl -u instagram-youtube-bot -f
```

### High disk usage

```bash
# Check what's using space
du -sh /root/instagram-youtube-bot/*

# Clean temporary files
python3 /root/instagram-youtube-bot/manage_bot.py cleanup

# Check bot.log size
ls -lh /root/instagram-youtube-bot/bot.log

# Rotate logs if too large
mv /root/instagram-youtube-bot/bot.log /root/instagram-youtube-bot/bot.log.old
```

---

## 📊 Monitoring

### Check Bot Health

```bash
# Is service running?
systemctl is-active instagram-youtube-bot

# How many videos uploaded?
python3 /root/instagram-youtube-bot/manage_bot.py status

# Recent activity
journalctl -u instagram-youtube-bot -n 20

# Disk usage
df -h /root
du -sh /root/instagram-youtube-bot
```

### Set Up Email Alerts (Optional)

```bash
# Install mail utilities
apt-get install -y ssmtp

# Create alert script
cat > /root/instagram-youtube-bot/alert.sh << 'EOF'
#!/bin/bash
STATUS=$(systemctl is-active instagram-youtube-bot)
if [ "$STATUS" != "active" ]; then
    echo "Bot is not running!" | mail -s "Bot Alert" your@email.com
fi
EOF

chmod +x /root/instagram-youtube-bot/alert.sh

# Add to crontab to check hourly
crontab -e
# Add: 0 * * * * /root/instagram-youtube-bot/alert.sh
```

---

## 🔄 Maintenance

### Regular Backups

```bash
# Backup upload history
cp /root/instagram-youtube-bot/uploaded_videos.json \
   /root/instagram-youtube-bot/uploaded_videos.json.backup

# Backup logs
cp /root/instagram-youtube-bot/bot.log \
   /root/instagram-youtube-bot/bot.log.backup
```

### Update System

```bash
# Update packages (safe)
apt-get update
apt-get upgrade -y

# Restart bot after updates
systemctl restart instagram-youtube-bot
```

### Rotate Logs

```bash
# Create log rotation config
cat > /etc/logrotate.d/instagram-youtube-bot << 'EOF'
/root/instagram-youtube-bot/bot.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
}
EOF
```

---

## 💡 Tips & Best Practices

### 1. Always Use Systemd for Production

```bash
# Creates automatic restarts
# Logs to journald
# Easy to manage
systemctl start instagram-youtube-bot
```

### 2. Monitor Uploads Database

```bash
# Check what's been uploaded
python3 /root/instagram-youtube-bot/manage_bot.py history 5

# If duplicates appear, reset tracker
rm /root/instagram-youtube-bot/uploaded_videos.json
# (Bot will re-verify with YouTube API)
```

### 3. Keep Logs Clean

```bash
# Archive old logs monthly
tar -czf /root/instagram-youtube-bot/logs/bot.log.$(date +%Y%m%d).tar.gz \
    /root/instagram-youtube-bot/bot.log
rm /root/instagram-youtube-bot/bot.log

# Restart bot
systemctl restart instagram-youtube-bot
```

### 4. Test Before Production

```bash
# Run setup verification
python3 /root/instagram-youtube-bot/test_setup.py

# Test with one upload
cd /root/instagram-youtube-bot
python3 -c "from bot import *; InstagramToYouTubeBot('target').run_once()"
```

### 5. Use Environment Variables

Instead of editing bot.py, use .env:

```bash
# Create .env file
cat > /root/instagram-youtube-bot/.env << 'EOF'
INSTAGRAM_USERNAME=target_username
YOUTUBE_CREDENTIALS=/root/instagram-youtube-bot/client_secret.json
UPLOAD_INTERVAL_MINUTES=30
YOUTUBE_PRIVACY_STATUS=public
EOF

# Make it readable only by root
chmod 600 /root/instagram-youtube-bot/.env
```

---

## 🚀 Production Checklist

Before letting the bot run 24/7:

- [ ] Run `python3 test_setup.py` - all tests pass
- [ ] Set `INSTAGRAM_USERNAME` correctly
- [ ] `client_secret.json` is present and valid
- [ ] First manual run works: `python3 bot.py` (wait 30 seconds)
- [ ] Manual upload appears on YouTube
- [ ] Check `uploaded_videos.json` has the entry
- [ ] Stop bot (Ctrl+C)
- [ ] Start via systemd: `systemctl start instagram-youtube-bot`
- [ ] Check status: `systemctl status instagram-youtube-bot`
- [ ] Monitor logs for 1 minute: `journalctl -u instagram-youtube-bot -f`
- [ ] Enable auto-start: `systemctl enable instagram-youtube-bot`
- [ ] Reboot and verify bot restarts automatically

---

## 📞 Getting Help

If something goes wrong:

1. **Check logs**: `journalctl -u instagram-youtube-bot -n 100`
2. **Run verification**: `python3 test_setup.py`
3. **Check manual run**: `cd /root/instagram-youtube-bot && python3 bot.py`
4. **Review**: [SETUP_GUIDE.md](SETUP_GUIDE.md#troubleshooting)
5. **Check**: [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md#troubleshooting)

---

## 🎯 Summary

**Key Commands for Daily Use:**

```bash
# Start/stop bot
systemctl start instagram-youtube-bot
systemctl stop instagram-youtube-bot

# Check status
systemctl status instagram-youtube-bot

# View logs
journalctl -u instagram-youtube-bot -f

# Bot management
python3 /root/instagram-youtube-bot/manage_bot.py status
python3 /root/instagram-youtube-bot/manage_bot.py history
```

Once set up, your bot will run automatically 24/7, uploading videos every 30 minutes! 🎉

---

For detailed configuration options, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
For troubleshooting, see [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md#troubleshooting)
