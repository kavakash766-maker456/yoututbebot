# Project File Guide

Complete overview of all files in the Instagram to YouTube Bot project.

## 🚀 Core Bot Files

### `bot.py`
**Main bot orchestration script**
- Entry point for the bot
- Handles scheduling (first upload immediately, then every 30 minutes)
- Coordinates Instagram downloading and YouTube uploading
- Implements logging and error handling
- Usage: `python bot.py`

### `instagram_handler.py`
**Instagram video download logic**
- Class: `InstagramHandler`
- Fetches latest videos from Instagram profiles
- Downloads video files locally
- Handles metadata extraction (captions, likes, comments)
- Cleans up temporary files

### `youtube_handler.py`
**YouTube video upload logic**
- Class: `YouTubeHandler`
- Handles OAuth 2.0 authentication with Google
- Uploads videos to YouTube with metadata
- Manages chunked uploads for large files
- Auto-refreshes tokens when needed

### `tracker.py`
**Upload history tracking**
- Class: `UploadTracker`
- Saves upload history to JSON file
- Prevents duplicate uploads
- Maintains mapping of Instagram → YouTube videos
- Tracks upload timestamps

## ⚙️ Configuration Files

### `config.py`
**Centralized configuration management**
- Class: `Config`
- Loads settings from environment variables
- Provides configuration validation
- Manages all bot settings in one place
- Supports .env file loading

### `requirements.txt`
**Python dependencies**
- All packages needed to run the bot
- Pinned versions for stability
- Install with: `pip install -r requirements.txt`

### `requirements-dev.txt`
**Development dependencies**
- Testing, formatting, and linting tools
- For development and testing only
- Optional file

### `.env.example`
**Example environment configuration**
- Template for configuration
- Copy to `.env` and fill in values
- Sensitive credentials go here
- Not committed to git

### `.gitignore`
**Git ignore rules**
- Prevents committing sensitive files
- Ignores logs and temporary files
- Keeps repository clean
- Protects credentials

## 📚 Documentation

### `README.md`
**Main documentation**
- Project overview
- Features summary
- Quick start instructions
- File structure
- Troubleshooting guide
- **Start here for overview**

### `QUICKSTART.md`
**5-minute setup guide**
- Fast setup instructions
- Minimal configuration needed
- Essential steps only
- Best for experienced users

### `SETUP_GUIDE.md`
**Detailed setup documentation** (RECOMMENDED)
- Step-by-step installation
- Complete YouTube API setup
- Configuration options
- Troubleshooting section
- Advanced customization
- **START HERE for first-time setup**

### `YOUTUBE_API_SETUP.md`
**YouTube API configuration guide**
- Google Cloud project creation
- OAuth 2.0 credentials setup
- Authorization flow explanation
- Quota information
- API troubleshooting
- **Best resource for YouTube API issues**

### `CHECKLIST.md`
**Pre-launch verification checklist**
- Prerequisites checklist
- Setup verification steps
- Final checks before running
- Troubleshooting if checks fail

## 🔧 Utility Scripts

### `test_setup.py`
**Setup verification utility**
- Tests all dependencies
- Verifies YouTube credentials
- Checks Instagram configuration
- Tests file permissions and disk space
- Tests internet connectivity
- Usage: `python test_setup.py`
- **Run this before first launch**

### `manage_bot.py`
**Bot management utility**
- View upload history
- Check bot statistics
- Reset authentication
- Clear history
- Manage logs
- Usage: `python manage_bot.py help`

### `run_bot.bat`
**Windows launcher script**
- Batch file for Windows
- Auto-installs dependencies if needed
- Sets up environment
- Launches bot with error handling
- Usage: Double-click or `run_bot.bat`

### `run_bot.sh`
**Linux/Mac launcher script**
- Shell script for Unix systems
- Auto-installs dependencies if needed
- Sets up environment
- Launches bot with error handling
- Usage: `chmod +x run_bot.sh && ./run_bot.sh`

## 📦 Container Files

### `Dockerfile`
**Docker container definition**
- Containerizes the bot
- Installs all dependencies
- Sets up environment
- For deployment in containers

### `docker-compose.yml`
**Docker Compose orchestration**
- Defines service configuration
- Volume mounts for persistence
- Environment variable management
- Usage: `docker-compose up -d`

## 📊 Auto-Generated Files

These files are created automatically when the bot runs:

### `token.pickle`
- YouTube OAuth 2.0 authentication token
- Created after first authorization
- Auto-refreshed by bot
- **Don't share or commit**

### `uploaded_videos.json`
- Upload history database
- Maps Instagram video IDs to YouTube URLs
- Prevents duplicate uploads
- Human-readable JSON format
- Example:
  ```json
  {
    "12345678901234567": {
      "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
      "upload_time": "2024-01-15T10:30:45",
      "instagram_id": "12345678901234567"
    }
  }
  ```

### `bot.log`
- Detailed activity log
- All operations recorded
- Errors and warnings logged
- Useful for debugging
- File grows over time (archive or delete periodically)

### `instagram_videos/`
- Temporary directory
- Stores downloaded videos temporarily
- Cleaned up after successful upload
- Can be manually deleted to free space

## 📋 File Structure Summary

```
ph bot/
├── Core Bot
│   ├── bot.py                    ← Main script
│   ├── instagram_handler.py      ← Instagram download
│   ├── youtube_handler.py        ← YouTube upload
│   ├── tracker.py                ← Upload tracking
│   └── config.py                 ← Configuration
│
├── Configuration
│   ├── requirements.txt           ← Dependencies
│   ├── requirements-dev.txt       ← Dev dependencies
│   ├── .env.example               ← Config template
│   └── .gitignore                 ← Git ignore rules
│
├── Documentation
│   ├── README.md                  ← Overview
│   ├── QUICKSTART.md              ← Quick setup
│   ├── SETUP_GUIDE.md             ← Detailed setup
│   ├── YOUTUBE_API_SETUP.md       ← API guide
│   ├── CHECKLIST.md               ← Pre-launch checklist
│   └── FILE_GUIDE.md              ← This file
│
├── Utilities
│   ├── test_setup.py              ← Verify setup
│   ├── manage_bot.py              ← Bot management
│   ├── run_bot.bat                ← Windows launcher
│   └── run_bot.sh                 ← Linux/Mac launcher
│
├── Container
│   ├── Dockerfile                 ← Docker image
│   └── docker-compose.yml         ← Docker compose
│
└── Auto-Generated (after first run)
    ├── token.pickle               ← Auth token
    ├── uploaded_videos.json       ← Upload history
    ├── bot.log                    ← Activity log
    ├── instagram_videos/          ← Temp downloads
    └── client_secret.json         ← YouTube credentials (you create)
```

## Getting Started

1. **Read**: Start with [README.md](README.md) for overview
2. **Setup**: Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed steps
3. **Verify**: Run `python test_setup.py` to verify setup
4. **Configure**: Set Instagram username
5. **Run**: Execute `python bot.py`
6. **Monitor**: Check `bot.log` for activity

## For Different Tasks

| Task | File |
|------|------|
| Understand the project | README.md |
| First time setup | SETUP_GUIDE.md |
| YouTube API issues | YOUTUBE_API_SETUP.md |
| Quick setup (experienced) | QUICKSTART.md |
| Verify setup works | test_setup.py |
| Debug problems | bot.log + manage_bot.py |
| Manage uploads/history | manage_bot.py |
| Container deployment | Dockerfile + docker-compose.yml |

## File Dependencies

```
bot.py
  ├→ instagram_handler.py
  ├→ youtube_handler.py
  ├→ tracker.py
  └→ client_secret.json (required at runtime)

youtube_handler.py
  └→ client_secret.json

test_setup.py
  └→ (standalone, tests other files)

manage_bot.py
  ├→ uploaded_videos.json (reads)
  └→ bot.log (reads)
```

## Troubleshooting by File

- **bot.py errors**: Check requirements.txt, youtube_handler.py authentication
- **Instagram issues**: Check instagram_handler.py, verify account is public
- **YouTube errors**: Check youtube_handler.py, client_secret.json, token.pickle
- **Upload failures**: Check tracker.py for file tracking issues
- **Missing config**: Check config.py and environment variables
- **Setup problems**: Run test_setup.py for diagnosis

---

Each file serves a specific purpose. Keep them organized and don't delete auto-generated files you might need for recovery!
