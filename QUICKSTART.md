# Quick Start Guide

## Prerequisites
- Python 3.8 or higher
- A target Instagram account (public)
- A YouTube account to upload to
- Google Cloud account

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get YouTube API Credentials
1. Visit: https://console.cloud.google.com/
2. Create → New Project (name: "Instagram-YouTube-Bot")
3. Go to APIs & Services → Library
4. Find and enable "YouTube Data API v3"
5. Go to APIs & Services → Credentials
6. Create → OAuth 2.0 Client ID → Desktop app
7. Download JSON and save as `client_secret.json` in this folder

### 3. Configure Instagram Account
Edit `bot.py` and change:
```python
INSTAGRAM_USERNAME = 'target_username'
```

Or use environment variable:
```bash
# Windows (Command Prompt)
set INSTAGRAM_USERNAME=target_username

# Windows (PowerShell)
$env:INSTAGRAM_USERNAME="target_username"

# Linux/Mac
export INSTAGRAM_USERNAME=target_username
```

### 4. Run!
```bash
python bot.py
```

First run will open a browser to authorize your YouTube account. After that, it runs automatically!

## What Happens
✓ Fetches latest videos from Instagram account
✓ Uploads first video immediately
✓ Every 30 minutes: uploads next video
✓ Tracks uploaded videos (no duplicates)
✓ Logs everything to `bot.log` and terminal

## Logs & History
- `bot.log` - All activities
- `uploaded_videos.json` - List of uploaded videos
- `instagram_videos/` - Temporary download folder

## Stop the Bot
Press `Ctrl + C` in the terminal

---

For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
