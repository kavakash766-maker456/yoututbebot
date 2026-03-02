# Dependencies Reference

Complete guide to all Python libraries used in the Instagram to YouTube Bot.

## Core Dependencies

### Media Download & Upload

#### `instaloader==4.14.0`
**Instagram downloader library**
- Fetches videos from public Instagram profiles
- Extracts captions, likes, and metadata
- Downloads media files
- Authentication via Instagram credentials (optional)
- Key Classes: `Instaloader`, `Profile`, `Post`

```python
import instaloader
loader = instaloader.Instaloader()
profile = instaloader.Profile.from_username(loader.context, 'username')
```

#### `google-api-python-client==2.100.0`
**Google API client library**
- Official library for Google APIs
- Used to interact with YouTube API
- Handles API requests and responses
- Key Methods: `build()`, `videos().insert()`

```python
from googleapiclient.discovery import build
youtube = build('youtube', 'v3', credentials=creds)
```

### YouTube Authentication

#### `google-auth-oauthlib==1.2.0`
**Google OAuth 2.0 library**
- Handles OAuth 2.0 authentication flow
- Opens browser for user authorization
- Manages credentials exchange
- Key Class: `InstalledAppFlow`

```python
from google_auth_oauthlib.flow import InstalledAppFlow
flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', scopes)
creds = flow.run_local_server(port=8080)
```

#### `google-auth-httplib2==0.2.0`
**Google Auth HTTP adapter**
- Provides HTTP transport for authenticated requests
- Works with httplib2 for request signing
- Handles credential refreshing
- Used internally by google-api-python-client

```python
from google.auth.transport.requests import Request
creds.refresh(Request())
```

### Task Scheduling

#### `schedule==1.2.1`
**Job scheduling library**
- Simple, human-readable scheduling
- Queues jobs at specified intervals
- Non-blocking scheduler
- Key Method: `schedule.every(X).minutes.do(function)`

```python
import schedule
schedule.every(30).minutes.do(upload_video)
while True:
    schedule.run_pending()
    time.sleep(1)
```

### HTTP & Data

#### `requests==2.31.0`
**HTTP library**
- Makes HTTP requests to APIs
- Handles timeouts and retries
- Common in Python projects
- Used for connectivity testing

```python
import requests
response = requests.head('https://www.instagram.com', timeout=5)
```

#### `python-dotenv==1.0.0`
**Environment variable loader**
- Loads variables from `.env` file
- Keeps secrets out of code
- Supports different environments
- Key Function: `load_dotenv()`

```python
from dotenv import load_dotenv
import os
load_dotenv()
username = os.getenv('INSTAGRAM_USERNAME')
```

## Development Dependencies (Optional)

### Testing

#### `pytest==7.4.0`
**Testing framework**
- Used for unit testing
- Powerful assertions and fixtures
- Plugin ecosystem
- Usage: `pytest test_file.py`

#### `pytest-cov==4.1.0`
**Code coverage for pytest**
- Measures test coverage
- Shows which code is tested
- Usage: `pytest --cov=bot test_setup.py`

### Code Quality

#### `black==23.12.0`
**Code formatter**
- Automatically formats Python code
- Enforces consistent style
- Opinionated but configurable
- Usage: `black bot.py`

#### `flake8==6.1.0`
**Linter**
- Checks for style violations
- Detects potential bugs
- Enforces PEP 8
- Usage: `flake8 bot.py`

#### `mypy==1.8.0`
**Static type checker**
- Checks type annotations
- Catches type-related errors
- Improves code quality
- Usage: `mypy bot.py`

## Installation

### Single Installation
```bash
pip install -r requirements.txt
```

### Individual Installs
```bash
# Core
pip install instaloader==4.14.0
pip install google-api-python-client==2.100.0
pip install google-auth-oauthlib==1.2.0
pip install google-auth-httplib2==0.2.0
pip install schedule==1.2.1
pip install python-dotenv==1.0.0
pip install requests==2.31.0

# Development (optional)
pip install pytest==7.4.0
pip install pytest-cov==4.1.0
pip install black==23.12.0
pip install flake8==6.1.0
pip install mypy==1.8.0
```

## Version Information

All versions are pinned for reproducibility:
- Guarantees same behavior across machines
- Prevents unexpected breakage from updates
- Can be updated with: `pip install --upgrade` (not recommended without testing)

## Dependency Graph

```
bot.py
  ├─ instaloader (Instagram download)
  ├─ google-api-python-client (YouTube API)
  │   └─ google-auth-httplib2 (Request signing)
  ├─ google-auth-oauthlib (OAuth 2.0 auth)
  ├─ schedule (30-minute timing)
  ├─ python-dotenv (Configuration)
  └─ requests (Connectivity tests)

test_setup.py
  └─ requests (Connection testing)

manage_bot.py
  └─ (No external dependencies)
```

## System Requirements

### Python
- **Version**: 3.8 or higher
- **Recommended**: 3.10+
- Check: `python --version`

### ffmpeg (for video handling)
- Required by instaloader for video processing
- **Windows**: Install via chocolatey: `choco install ffmpeg`
- **Mac**: Install via brew: `brew install ffmpeg`
- **Linux**: Install via apt: `apt-get install ffmpeg`

### Network
- Stable internet connection required
- Access to instagram.com and googleapis.com
- No proxy blocking

### Disk Space
- At least 2GB for temporary downloads
- Additional space for logs and database

## Troubleshooting Installs

### "No module named X"
```bash
# Reinstall from requirements
pip install -r requirements.txt

# Or individual
pip install package_name
```

### "Version conflict"
```bash
# Clear cache and reinstall
pip install --force-reinstall -r requirements.txt
```

### "ffmpeg not found"
```bash
# Windows
choco install ffmpeg

# Mac
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg
```

### "Permission denied"
```bash
# Use --user flag
pip install --user -r requirements.txt

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Virtual Environment (Recommended)

Using a virtual environment keeps dependencies clean:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run bot
python bot.py

# Deactivate when done
deactivate
```

## Alternative: Docker

If you have Docker installed:

```bash
# Build image
docker build -t instagram-youtube-bot .

# Run container
docker run -e INSTAGRAM_USERNAME=target -v $(pwd)/credentials:/app/credentials instagram-youtube-bot
```

## Updating Dependencies

To update all packages to latest compatible versions:

```bash
pip install --upgrade -r requirements.txt
```

⚠️ **Warning**: This may introduce breaking changes. Test thoroughly!

## Security Notes

1. **No credentials in requirements.txt**: Secrets go in `.env` file
2. **All packages from PyPI**: Verified official sources
3. **Pinned versions**: Prevents supply chain attacks from newer versions
4. **Limited scope**: Each library has minimal permissions

## Common Install Issues

| Error | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError` | Package not installed | Run `pip install -r requirements.txt` |
| `Version conflict` | Incompatible versions | Use virtual environment |
| `Permission denied` | Trying to install system-wide | Use `pip install --user` or venv |
| `ffmpeg not found` | System dependency missing | Install ffmpeg separately |
| `Timeout error` | Slow internet | Try `pip install --default-timeout=1000` |

## More Information

- **instaloader**: https://instaloader.github.io/
- **Google Auth**: https://developers.google.com/auth
- **Schedule**: https://schedule.readthedocs.io/
- **Python packaging**: https://packaging.python.org/

---

All dependencies are stable, widely-used libraries maintained by reputable developers.
