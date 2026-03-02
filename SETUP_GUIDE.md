# Instagram to YouTube Bot - Setup Guide

## Overview
This bot automatically downloads videos from an Instagram account and uploads them to a YouTube channel every 30 minutes. The first video uploads immediately, then it waits 30 minutes between uploads.

## Installation

### 1. Install Python Dependencies
First, make sure you have Python 3.8+ installed. Then install the required libraries:

```bash
pip install -r requirements.txt
```

### 2. YouTube API Setup (Important!)

Follow these steps to get your YouTube API credentials:

#### Step 1: Create a Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (click dropdown at top, then "New Project")
3. Give it a name like "Instagram-YouTube-Bot"
4. Wait for the project to be created

#### Step 2: Enable YouTube Data API v3
1. In the Cloud Console, go to APIs & Services > Library
2. Search for "YouTube Data API v3"
3. Click on it and click "Enable"

#### Step 3: Create OAuth 2.0 Credentials
1. Go to APIs & Services > Credentials
2. Click "Create Credentials" > "OAuth 2.0 Client ID"
3. You may need to configure the OAuth consent screen first:
   - Click "Configure Consent Screen"
   - Select "External" for User Type
   - Fill in basic app info (App name, Support email, etc.)
   - Add the following scopes: `https://www.googleapis.com/auth/youtube.upload`
   - Add test users (your account)
4. Back to Creating Credentials:
   - Choose "Desktop application"
   - Click "Create"
   - Click "Download" to get the JSON file

#### Step 4: Save Credentials
1. Download the JSON file from the previous step
2. Rename it to `client_secret.json`
3. Place it in the same directory as `bot.py`

**IMPORTANT**: The OAuth consent screen will open in your browser when you first run the bot. You'll need to authorize the bot to access your YouTube account.

## Configuration

### Set Instagram Username
Before running the bot, you need to specify the Instagram account to download from.

**Option 1: Environment Variable (Recommended)**
```bash
# Windows Command Prompt
set INSTAGRAM_USERNAME=target_instagram_username

# Windows PowerShell
$env:INSTAGRAM_USERNAME="target_instagram_username"

# Linux/Mac
export INSTAGRAM_USERNAME=target_instagram_username
```

**Option 2: Edit the Script**
Edit `bot.py` and change the line:
```python
INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME', 'target_username')
```
to:
```python
INSTAGRAM_USERNAME = 'actual_instagram_username'
```

## Running the Bot

### First Time Setup
```bash
python bot.py
```

The first time you run it, a browser window will open asking you to authorize the bot to access your YouTube account. After authorization:
1. You'll be redirected to `http://localhost:8080/`
2. The bot will create a `token.pickle` file to remember your credentials
3. The bot will start uploading videos

### Regular Use
Simply run:
```bash
python bot.py
```

## Features

✓ **Immediate First Upload**: Uploads the first video as soon as the script starts
✓ **30-Minute Interval**: Subsequent videos upload every 30 minutes
✓ **Duplicate Prevention**: Tracks uploaded videos to avoid re-uploading
✓ **Error Handling**: Handles network issues and API limits gracefully
✓ **Detailed Logging**: Logs all activities to `bot.log` and terminal

## Project Structure

```
├── bot.py                    # Main bot script
├── instagram_handler.py      # Instagram download logic
├── youtube_handler.py        # YouTube upload logic
├── tracker.py                # Duplicate tracking
├── requirements.txt          # Python dependencies
├── client_secret.json        # YouTube API credentials (you create this)
├── token.pickle              # Auth token (auto-generated)
├── uploaded_videos.json      # Upload history (auto-generated)
├── bot.log                   # Log file (auto-generated)
└── instagram_videos/         # Temp folder for downloads (auto-generated)
```

## Tracking & Monitoring

### Check Upload History
The bot maintains a `uploaded_videos.json` file with all uploaded videos:
```json
{
  "12345678901234567": {
    "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "upload_time": "2024-01-15T10:30:45.123456",
    "instagram_id": "12345678901234567"
  }
}
```

### View Logs
- **Real-time**: Watch the terminal output while running
- **Historical**: Check `bot.log` for all activities

## Troubleshooting

### "Instagram username not found"
- Make sure the Instagram profile is public
- Check the username spelling (it's case-sensitive)

### "YouTube API error 401 Unauthorized"
- Delete `token.pickle` and run the bot again
- Re-authorize when the browser opens

### "Video file not found"
- Make sure you have enough disk space
- Check internet connection for Instagram downloads

### "50 uploads per day limit"
- YouTube has daily upload limits for new accounts
- The bot will skip and retry the next cycle

## Advanced Configuration

### Change Upload Interval
In `bot.py`, change this line:
```python
schedule.every(30).minutes.do(self.run_once)
```

For example, to upload every 15 minutes:
```python
schedule.every(15).minutes.do(self.run_once)
```

Or every 1 hour:
```python
schedule.every(1).hours.do(self.run_once)
```

### Fetch More Videos
In `bot.py`, in the `fetch_videos_from_instagram` method:
```python
videos = self.instagram_handler.get_latest_videos(
    self.instagram_username,
    max_videos=10  # Change this number
)
```

### Change Video Privacy
In `youtube_handler.py`, change the privacy status:
```python
'status': {
    'privacyStatus': 'public'  # Options: public, unlisted, private
}
```

## Important Notes

1. **Respect Copyright**: Only download and upload videos you have permission to use
2. **Instagram ToS**: Instaloader may be against Instagram's ToS - use at your own risk
3. **YouTube ToS**: Make sure your uploads comply with YouTube's community guidelines
4. **Rate Limiting**: Instagram and YouTube have rate limits - the bot includes error handling
5. **Credentials**: Keep your `client_secret.json` and `token.pickle` files secure
6. **Free Tier Limits**: 
   - Instagram: Limited by account restrictions
   - YouTube: Limited to 50 uploads per day for new accounts

## Getting Help

For issues:
1. Check the `bot.log` file for error details
2. Verify YouTube API credentials are correctly set up
3. Ensure you have stable internet connection
4. Make sure the Instagram account is public

Enjoy automating your video uploads! 🚀
