# Pre-Launch Checklist

Use this checklist to verify everything is set up correctly before launching the bot.

## Prerequisites
- [ ] Python 3.8 or higher installed
- [ ] Internet connection (stable, required for both Instagram and YouTube)
- [ ] Public Instagram account to download from
- [ ] YouTube account to upload to
- [ ] Google Cloud account

## Installation
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] All source files present:
  - [ ] `bot.py`
  - [ ] `instagram_handler.py`
  - [ ] `youtube_handler.py`
  - [ ] `tracker.py`
  - [ ] `config.py`

## YouTube API Configuration
- [ ] Google Cloud Project created
- [ ] YouTube Data API v3 enabled
- [ ] OAuth 2.0 Client ID created (Desktop app type)
- [ ] `client_secret.json` downloaded and placed in project folder
- [ ] `client_secret.json` is in the same directory as `bot.py`

## Instagram Configuration
- [ ] Target Instagram account is public
- [ ] Instagram username verified (case-sensitive)
- [ ] Environment variable set OR username hardcoded in bot.py:
  ```bash
  set INSTAGRAM_USERNAME=your_username
  ```

## Disk Space & System
- [ ] At least 2GB free disk space (for temporary video downloads)
- [ ] No antivirus blocking Python or API calls
- [ ] Firewall allows outbound connections to Instagram and Google APIs

## Run Configuration
- [ ] On Windows: Either use `run_bot.bat` or set `INSTAGRAM_USERNAME` before running
- [ ] On Linux/Mac: Make scripts executable: `chmod +x run_bot.sh`
- [ ] Understand that first run will open browser for YouTube authorization

## Pre-Flight Checks

### Test Install
```bash
python -c "import instaloader; import googleapiclient; print('Dependencies OK')"
```

### Test Instagram Connection
```python
python
>>> import instaloader
>>> loader = instaloader.Instaloader()
>>> profile = instaloader.Profile.from_username(loader.context, 'instagram')
>>> print('Instagram connection OK')
```

### Test File Permissions
```bash
# Windows: Check you can write files
python -c "open('test.txt', 'w').write('test'); import os; os.remove('test.txt'); print('File permissions OK')"

# Linux/Mac: Same as above
```

## Storage & Monitoring
- [ ] `bot.log` location noted (for troubleshooting)
- [ ] Plan for long-term storage (videos accumulate in `uploaded_videos.json`)
- [ ] Understand bot will create folders:
  - `instagram_videos/` (temporary)
  - Logs and JSON files in project directory

## Understanding the Flow
- [ ] Understand first video uploads immediately
- [ ] Understand subsequent videos upload every 30 minutes (configurable)
- [ ] Understand bot tracks uploads to prevent duplicates
- [ ] Understand bot logs all activity to terminal and `bot.log`

## Security
- [ ] `client_secret.json` and `token.pickle` not shared
- [ ] Credentials files not committed to git
- [ ] `.gitignore` includes: `client_secret.json`, `token.pickle`, `.env`, `bot.log`
- [ ] Understand bot stores credentials locally

## Final Steps
- [ ] Read through [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions
- [ ] Read through [README.md](README.md) for overview
- [ ] Review [bot.py](bot.py) to understand the flow
- [ ] Set Instagram username
- [ ] Run the bot: `python bot.py`
- [ ] Authorize when browser opens
- [ ] Watch terminal for first upload

## Troubleshooting Resources
- [ ] Bookmark [SETUP_GUIDE.md](SETUP_GUIDE.md#troubleshooting) troubleshooting section
- [ ] Know how to read `bot.log` for error messages
- [ ] Know how to delete `token.pickle` to re-authorize YouTube
- [ ] Know how to check Instagram account is public

## After Launch
- [ ] Monitor first upload (watch terminal)
- [ ] Check `uploaded_videos.json` to confirm tracking works
- [ ] Verify YouTube video appears on your channel
- [ ] Let it run for at least 2 cycles (60 minutes) before letting it run unattended
- [ ] Check `bot.log` for any errors or warnings

---

✅ **Ready to launch?** Run: `python bot.py`

**Need help?** Check SETUP_GUIDE.md or README.md
