# Instagram to YouTube Bot 🤖

A Python automation bot that downloads videos from an Instagram account and automatically uploads them to YouTube every 30 minutes.

## ✨ Features

- **Immediate First Upload**: Uploads the first video instantly when the script starts
- **30-Minute Interval**: Uploads subsequent videos every 30 minutes (configurable)
- **Smart Duplicate Prevention**: Tracks all uploaded videos to prevent re-uploads
- **Error Handling**: Handles network issues, API limits, and temporary failures gracefully
- **Detailed Logging**: Comprehensive logs to track all operations
- **Automatic Authentication**: Handles YouTube OAuth 2.0 seamlessly
- **Resume Support**: Works with your existing upload history

## 📋 Requirements

- Python 3.8 or higher
- Public Instagram account to download from
- YouTube account to upload to
- Google Cloud API credentials (free tier works!)

## 🚀 Quick Start

### 1. Install
```bash
pip install -r requirements.txt
```

### 2. Get YouTube Credentials
- Go to [Google Cloud Console](https://console.cloud.google.com/)
- Create a new project
- Enable YouTube Data API v3
- Create OAuth 2.0 Client ID (Desktop app)
- Download and save as `client_secret.json`

### 3. Configure
```bash
set INSTAGRAM_USERNAME=target_username
# or on Mac/Linux: export INSTAGRAM_USERNAME=target_username
```

### 4. Run
```bash
python bot.py
```

That's it! The bot will:
- Upload first video immediately
- Wait 30 minutes
- Upload next video
- Repeat forever (until you stop it)

## 📁 File Structure

| File | Purpose |
|------|---------|
| `bot.py` | Main bot orchestration |
| `instagram_handler.py` | Instagram download logic |
| `youtube_handler.py` | YouTube upload logic |
| `tracker.py` | Upload history tracking |
| `requirements.txt` | Python dependencies |
| `SETUP_GUIDE.md` | Detailed setup instructions |
| `QUICKSTART.md` | 5-minute quick setup |

## 🔧 Configuration

### Instagram Username
Set via environment variable or edit `bot.py`:
```python
INSTAGRAM_USERNAME = 'your_target_username'
```

### Upload Interval
Default is 30 minutes. Change in `bot.py`:
```python
schedule.every(30).minutes.do(self.run_once)  # Change 30 to desired minutes
```

### Video Visibility
In `youtube_handler.py`, change privacy status:
```python
'privacyStatus': 'public'  # public, unlisted, or private
```

## 📊 Output Files

**Auto-generated after first run:**
- `token.pickle` - YouTube authentication token
- `uploaded_videos.json` - Upload history
- `bot.log` - Detailed activity log

## 🛑 Troubleshooting

| Issue | Solution |
|-------|----------|
| Instagram not found | Verify account name and that it's public |
| YouTube 401 error | Delete `token.pickle` and re-authorize |
| Video file not found | Check disk space and internet connection |
| Upload limit reached | YouTube limits new accounts to 50/day |

## ⚙️ Advanced

### Batch Upload Multiple Videos
In `bot.py`:
```python
# Upload first 5 videos immediately
for _ in range(5):
    self.run_once()
    time.sleep(60)  # 1 minute between uploads
```

### Fetch More Videos
In `bot.py`:
```python
videos = self.instagram_handler.get_latest_videos(
    self.instagram_username,
    max_videos=20  # Increase from 10 to 20
)
```

### Run as Background Service

**Windows:**
```powershell
# Run in background using PowerShell
Start-Process python bot.py -WindowStyle Hidden
```

**Linux/Mac:**
```bash
# Run in background
nohup python bot.py > bot.log 2>&1 &
```

## ⚠️ Important Notes

1. **Respect Copyright**: Only download videos you have permission to redistribute
2. **Terms of Service**: 
   - Instaloader may violate Instagram ToS - use at your own risk
   - Ensure uploads comply with YouTube Community Guidelines
3. **Rate Limits**: Both platforms have daily limits
   - YouTube: 50 uploads/day for new accounts
   - Instagram: Account restrictions apply
4. **Security**: Keep credentials files (`client_secret.json`, `token.pickle`) secure

## 📝 How It Works

1. **Fetch**: Gets latest videos from target Instagram account
2. **Filter**: Checks if videos have already been uploaded
3. **Download**: Saves videos locally from Instagram
4. **Upload**: Uploads video to YouTube with title and description
5. **Track**: Records upload in `uploaded_videos.json`
6. **Clean**: Removes temporary files
7. **Wait**: Sleeps for 30 minutes, then repeats

## 🔐 Privacy & Security

- YouTube credentials stored locally in `token.pickle`
- No data sent to third parties
- API keys required but never logged
- All operations logged to `bot.log`

## 📚 Dependencies

```
instaloader==4.14.0
google-auth-oauthlib==1.2.0
google-auth-httplib2==0.2.0
google-api-python-client==2.100.0
schedule==1.2.1
python-dotenv==1.0.0
requests==2.31.0
```

## 🎯 Use Cases

- **Content Repurposing**: Aggregate Instagram reels on YouTube
- **Multi-Platform Strategy**: Maintain presence on multiple platforms
- **Content Curation**: Create compilations of your favorite creators
- **Testing**: Experiment with content timing and formats

## 📞 Support

1. Check `bot.log` for error details
2. Review [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions
3. Verify YouTube API credentials are set up correctly
4. Ensure stable internet connection

## 📄 License

This project is provided as-is. Use responsibly and respect all applicable terms of service.

---

**Ready to automate?** Start with [QUICKSTART.md](QUICKSTART.md) 🚀
