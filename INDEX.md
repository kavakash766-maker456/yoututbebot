# 🤖 Instagram to YouTube Bot - Complete Setup & Documentation

**Welcome to the Instagram to YouTube Bot!** This is your complete automation solution.

## 📖 Start Here

**Choose your path based on your experience level:**

### 👶 Complete Beginner - Desktop (Recommended Path)
1. **Start**: Read [README.md](README.md) - understand what this does
2. **Setup**: Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) - step-by-step with screenshots
3. **YouTube API**: Follow [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md) - get your credentials
4. **Verify**: Run `python test_setup.py` - make sure everything works
5. **Go!**: Run `python bot.py` - watch your first video upload!

### 🖥️ Beginner - Ubuntu VPS as Root
1. **Start**: Read [README.md](README.md) - understand what this does
2. **Quick**: Follow [VPS_QUICK_START.md](VPS_QUICK_START.md) - 5-minute VPS setup ⭐ **BEST FOR VPS**
3. **Detailed**: Or follow [UBUNTU_VPS_GUIDE.md](UBUNTU_VPS_GUIDE.md) - comprehensive guide
4. **Verify**: Run `python3 test_setup.py` - make sure everything works
5. **Go!**: Bot runs automatically as systemd service

### ⚡ Quick Setup (Experienced Users)
1. Open [QUICKSTART.md](QUICKSTART.md)
2. Follow the 5-minute setup
3. Run the bot!

### 🔧 Configuration & Advanced
- [config.py](config.py) - All settings in one place
- [FILE_GUIDE.md](FILE_GUIDE.md) - What each file does
- [DEPENDENCIES.md](DEPENDENCIES.md) - About the libraries

### 🐛 Debugging & Troubleshooting
1. Run: `python test_setup.py` - diagnose issues
2. Check: `bot.log` - see what happened
3. Use: `python manage_bot.py status` - check bot health
4. Read: [SETUP_GUIDE.md#troubleshooting](SETUP_GUIDE.md) - common issues

### � Docker Deployment
If you know Docker:
```bash
docker-compose up -d
```

### 🖥️ VPS Deployment (Linux/Ubuntu as Root)
If deploying on a VPS:
1. Follow [UBUNTU_VPS_GUIDE.md](UBUNTU_VPS_GUIDE.md) - VPS-specific setup
2. Or run quick setup: `bash vps_setup.sh`
3. Use systemd service for auto-start

## 📚 Complete Documentation Map

| Document | Purpose | Best For |
|----------|---------|----------|
| [README.md](README.md) | Project overview & features | Understanding what this does |
| [QUICKSTART.md](QUICKSTART.md) | 5-minute setup | Fast configuration |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | Detailed step-by-step guide | **Most desktop users** |
| [VPS_QUICK_START.md](VPS_QUICK_START.md) | 5-minute VPS setup | **VPS users - START HERE** |
| [UBUNTU_VPS_GUIDE.md](UBUNTU_VPS_GUIDE.md) | Comprehensive VPS guide | VPS deep dive & management |
| [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md) | YouTube API configuration | Getting YouTube credentials |
| [DEPENDENCIES.md](DEPENDENCIES.md) | Library reference | Understanding packages |
| [FILE_GUIDE.md](FILE_GUIDE.md) | What each file does | Project structure |
| [CHECKLIST.md](CHECKLIST.md) | Pre-launch verification | Making sure everything works |
| [INDEX.md](INDEX.md) | This file | Navigating the project |

## 🚀 Quick Commands

### First Time Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run setup verification
python test_setup.py

# 3. Set Instagram username (Windows)
set INSTAGRAM_USERNAME=target_username

# 4. Run the bot!
python bot.py
```

### Daily Use
```bash
# Run the bot (will upload first video immediately, then every 30 min)
python bot.py

# On Windows, you can also use:
run_bot.bat

# On Linux/Mac:
./run_bot.sh
```

### Management
```bash
# Check status and statistics
python manage_bot.py status

# View upload history
python manage_bot.py history

# Check recent logs
python manage_bot.py logs

# Reset YouTube authentication
python manage_bot.py reset-auth

# Clean up temporary files
python manage_bot.py cleanup
```

## 🎯 What This Bot Does

**In 30 seconds:**
1. Downloads videos from an Instagram account
2. Uploads them to your YouTube channel
3. Does first upload immediately
4. Then uploads one video every 30 minutes
5. Tracks uploads to avoid duplicates
6. Logs everything for troubleshooting

**Why use it?**
- 📱 Multi-platform presence (Instagram + YouTube)
- ⏰ Automate content distribution
- 📊 Content aggregation
- 🤖 Set it and forget it

## 📋 System Requirements

- **Python**: 3.8+
- **Internet**: Stable connection
- **Instagram**: Public account to download from
- **YouTube**: Account to upload to
- **Google Cloud**: Free account for API credentials
- **Disk**: 2GB free for temporary files
- **OS**: Windows, Mac, or Linux

## ⚙️ Core Components

| File | Purpose |
|------|---------|
| [bot.py](bot.py) | Main bot - runs the automation |
| [instagram_handler.py](instagram_handler.py) | Downloads from Instagram |
| [youtube_handler.py](youtube_handler.py) | Uploads to YouTube |
| [tracker.py](tracker.py) | Tracks uploaded videos |
| [config.py](config.py) | Configuration management |

## 🔐 Security & Privacy

✅ **What's secure:**
- Credentials stored locally only
- No data sent to third parties
- Token auto-refreshes securely
- All operations logged locally

⚠️ **Keep secure:**
- `client_secret.json` - never share
- `token.pickle` - delete if compromised
- `.env` file - keep credentials safe

## 🆘 Getting Help

### For Setup Issues
1. Check [SETUP_GUIDE.md](SETUP_GUIDE.md#troubleshooting)
2. Run `python test_setup.py`
3. Check `bot.log` for error messages
4. Review the specific issue documentation:
   - YouTube API: [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md#troubleshooting)
   - Dependencies: [DEPENDENCIES.md](DEPENDENCIES.md#troubleshooting-installs)
   - Files: [FILE_GUIDE.md](FILE_GUIDE.md#troubleshooting-by-file)

### Most Common Issues

**"Python not found"**
→ Install Python from python.org

**"client_secret.json not found"**
→ Follow [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md)

**"INSTAGRAM_USERNAME not set"**
→ Run: `set INSTAGRAM_USERNAME=your_username`

**"YouTube API error"**
→ Delete `token.pickle` and re-authorize

**"Can't find videos"**
→ Make sure Instagram account is public

## 📊 Project Statistics

- **Total Files**: 20+
- **Lines of Code**: ~800 (core bot)
- **Documentation**: 2000+ lines
- **Dependencies**: 7 (production), 5 (development)
- **Test Coverage**: Setup verification included

## 🎓 Learning Path

**New to Python - Desktop?**
1. Read [README.md](README.md)
2. Understand [FILE_GUIDE.md](FILE_GUIDE.md)
3. Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) step-by-step
4. Run `python test_setup.py` to verify
5. Run `python bot.py` to start

**Deploying on Ubuntu VPS?**
1. Read [README.md](README.md) for overview
2. Follow [VPS_QUICK_START.md](VPS_QUICK_START.md) - 5 minutes to deploy!
3. Or use [UBUNTU_VPS_GUIDE.md](UBUNTU_VPS_GUIDE.md) for detailed steps
4. Run `python3 test_setup.py` to verify
5. Start service: `systemctl start instagram-youtube-bot`

**Experienced with Python?**
1. Skim [QUICKSTART.md](QUICKSTART.md)
2. Check [config.py](config.py) for options
3. For VPS: See [VPS_QUICK_START.md](VPS_QUICK_START.md)
4. Run `python bot.py` or `systemctl start instagram-youtube-bot`

**DevOps/Docker?**
1. Check [Dockerfile](Dockerfile)
2. Use [docker-compose.yml](docker-compose.yml)
3. Customize as needed

## 🔄 Workflow

```
Every 30 Minutes (first upload immediate):
┌─────────────────────────────────────┐
│ 1. Fetch latest Instagram videos    │
│ 2. Filter out already-uploaded ones │
│ 3. Download next video from IG      │
│ 4. Upload to YouTube                │
│ 5. Record upload in JSON            │
│ 6. Clean up temporary files         │
│ 7. Wait 30 minutes (or immediately  │
│    for first video)                 │
└─────────────────────────────────────┘
```

## 💡 Tips & Tricks

### Run in Background (Windows)
```powershell
Start-Process python bot.py -WindowStyle Hidden
```

### Run in Background (Linux/Mac)
```bash
nohup python bot.py > bot.log 2>&1 &
```

### Monitor Uploads
```bash
# Keep watching the log
tail -f bot.log

# Or check status anytime
python manage_bot.py status
```

### Adjust Upload Frequency
Edit `bot.py` line ~350:
```python
schedule.every(30).minutes.do(self.run_once)  # Change 30 to desired minutes
```

### Change Video Visibility
Edit `youtube_handler.py` line ~80:
```python
'privacyStatus': 'public'  # public, unlisted, or private
```

## 📈 Scaling

- **One account**: Works great with default settings
- **Multiple accounts**: Create separate instances with different config
- **High volume**: Increase max_videos_to_fetch in config.py
- **Docker**: Use docker-compose for easy scaling

## 🚨 Limits You Should Know

**YouTube:**
- Free tier: 10,000 units/day
- Each upload: ~1,500 units
- Max uploads: ~6/day (free tier)
- Solution: Upgrade quota or extend upload interval

**Instagram:**
- Public accounts: Unlimited
- Private accounts: Cannot access
- Rate limits: Apply after many requests
- Solution: Use longer intervals

## 📝 Logging & Monitoring

Every action is logged:
- `bot.log` - Activity log (plain text)
- `uploaded_videos.json` - Upload database
- Terminal output - Real-time updates

Check logs:
```bash
# Last 50 lines
python manage_bot.py logs

# Last 100 lines
python manage_bot.py logs 100

# Or just read the file
more bot.log
```

## 🎯 Use Cases

✅ **Great for:**
- Content creators with Instagram & YouTube
- Building cross-platform presence
- Automating video distribution
- Content aggregation

❌ **Not for:**
- Copyrighted content without permission
- Spam or bot activity
- Violating platform ToS
- Copyright infringement

## 🆕 What's Included

- ✅ Full production-ready bot code
- ✅ Comprehensive documentation (11+ guides)
- ✅ Setup verification script
- ✅ Management utility
- ✅ Docker support
- ✅ VPS deployment support (systemd service)
- ✅ Error handling & logging
- ✅ Duplicate prevention
- ✅ Launcher scripts (Windows, Mac, Linux, VPS)

## 🎉 Ready to Start?

### Deploying on Ubuntu VPS?
→ Follow [VPS_QUICK_START.md](VPS_QUICK_START.md) ⭐ **Best for VPS**

### Absolute First Time (Desktop)?
→ Follow [SETUP_GUIDE.md](SETUP_GUIDE.md)

### Have Python installed?
→ Follow [QUICKSTART.md](QUICKSTART.md)

### Want to understand first?
→ Read [README.md](README.md)

### Something not working?
→ Run `python test_setup.py`

---

## 📚 Full File Index

**Documentation (Read These)**
- [README.md](README.md) - Project overview
- [QUICKSTART.md](QUICKSTART.md) - Quick setup
- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Detailed setup
- [VPS_QUICK_START.md](VPS_QUICK_START.md) - **VPS 5-minute setup** ⭐
- [UBUNTU_VPS_GUIDE.md](UBUNTU_VPS_GUIDE.md) - Detailed VPS guide
- [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md) - API guide
- [CHECKLIST.md](CHECKLIST.md) - Pre-launch checklist
- [FILE_GUIDE.md](FILE_GUIDE.md) - File reference
- [DEPENDENCIES.md](DEPENDENCIES.md) - Package reference
- [INDEX.md](INDEX.md) - This navigation guide

**Core Bot (Don't modify unless you know Python)**
- [bot.py](bot.py) - Main bot script
- [instagram_handler.py](instagram_handler.py) - Instagram logic
- [youtube_handler.py](youtube_handler.py) - YouTube logic
- [tracker.py](tracker.py) - Upload tracking
- [config.py](config.py) - Configuration

**Configuration**
- [requirements.txt](requirements.txt) - Dependencies
- [requirements-dev.txt](requirements-dev.txt) - Dev dependencies
- [.env.example](.env.example) - Environment variable template
- [.gitignore](.gitignore) - Git ignore rules

**Utilities (Helpful Scripts)**
- [test_setup.py](test_setup.py) - Verify setup
- [manage_bot.py](manage_bot.py) - Bot management
- [run_bot.bat](run_bot.bat) - Windows launcher
- [run_bot.sh](run_bot.sh) - Linux/Mac/VPS launcher

**VPS Deployment (Ubuntu/Linux)**
- [vps_setup.sh](vps_setup.sh) - Automated VPS setup (run after downloading bot files)
- [vps_deploy.sh](vps_deploy.sh) - Alternative deployment script
- [instagram-youtube-bot.service](instagram-youtube-bot.service) - Systemd service file

**Docker Deployment**
- [Dockerfile](Dockerfile) - Docker image
- [docker-compose.yml](docker-compose.yml) - Docker Compose config

---

**Good luck with your Instagram to YouTube automation! 🚀**

For any questions, check the relevant documentation file listed above.
