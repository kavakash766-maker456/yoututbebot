# YouTube API Setup - Detailed Guide

## Step-by-Step YouTube API Configuration

This guide walks you through getting your YouTube API credentials.

## Prerequisites
- Google account
- Access to Google Cloud Console (free)

## Step 1: Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click the project dropdown at the top (shows "Select a Project")
3. Click "NEW PROJECT"
4. Enter project name: `Instagram-YouTube-Bot`
5. Click "CREATE"
6. Wait for project to be created (may take a minute)

## Step 2: Enable YouTube Data API v3

1. In the Cloud Console, click the menu icon (☰) in top-left
2. Go to "APIs & Services" → "Library"
3. Search for "YouTube Data API v3"
4. Click on the result
5. Click the blue "ENABLE" button
6. Wait for API to be enabled

## Step 3: Create OAuth 2.0 Credentials

### Part A: Configure OAuth Consent Screen (if needed)

1. In the Console, go to "APIs & Services" → "Credentials"
2. Look for warning about "OAuth consent screen not configured"
3. Click "CONFIGURE CONSENT SCREEN"
4. Choose "External" (for personal use)
5. Click "CREATE"
6. Fill in the form:
   - **App name**: `Instagram YouTube Bot`
   - **User support email**: Your email
   - **Developer contact email**: Your email
7. Click "SAVE AND CONTINUE"
8. On "Scopes" page, click "ADD OR REMOVE SCOPES"
9. Search for `youtube.upload` in the search box
10. Check the checkbox for `https://www.googleapis.com/auth/youtube.upload`
11. Click "UPDATE"
12. Click "SAVE AND CONTINUE"
13. On "Test users" page, click "ADD USERS"
14. Add your Google account email
15. Click "SAVE AND CONTINUE"
16. Review and click "BACK TO DASHBOARD"

### Part B: Create Client ID

1. In "APIs & Services" → "Credentials"
2. Click "CREATE CREDENTIALS"
3. Select "OAuth 2.0 Client ID"
4. Choose "Desktop application" as Application type
5. Name it: `Instagram-YouTube-Bot-Client`
6. Click "CREATE"
7. Click "DOWNLOAD" (JSON file)
8. You may see a dialog with credentials - you can close it
9. A `client_secret_*.json` file will download

## Step 4: Save Credentials File

1. Locate the downloaded JSON file (usually in your Downloads folder)
2. It will be named something like `client_secret_XXXXXX.json`
3. Rename it to: `client_secret.json`
4. Move it to your bot project folder (same directory as `bot.py`)

## Verify Setup

```bash
# Check file exists
dir client_secret.json  # Windows
ls client_secret.json   # Mac/Linux

# Check file is valid JSON
python -m json.tool client_secret.json
```

If valid, you should see JSON output.

## First Run Authorization

When you run the bot for the first time:

1. A browser window will automatically open
2. You'll see "Instagram-YouTube-Bot wants to access your Google Account"
3. Click "Continue" (you're the bot owner)
4. You may see a security warning - click "Advanced"
5. Click "Go to Instagram-YouTube-Bot (unsafe)" (this is safe, it's your app)
6. Grant permission for YouTube upload access
7. You'll be redirected to `http://localhost:8080/`
8. The bot will create `token.pickle` file (stores your auth token)
9. Bot will start uploading!

## Troubleshooting

### "client_secret.json not found"
- Make sure file is in the same directory as bot.py
- Check filename is exactly `client_secret.json` (case-sensitive on Mac/Linux)

### "Invalid credentials" error
- Delete `token.pickle` file
- Run the bot again
- Re-authorize when browser opens

### "Invalid client" error
- Make sure `client_secret.json` is from the correct project
- Re-download the file and try again

### Browser doesn't open automatically
- Manually go to http://localhost:8080/ in your browser
- If that doesn't show anything, wait 10 seconds and refresh

### "Scope not configured"
- Check that you added the youtube.upload scope to OAuth consent screen
- Delete token.pickle and try again

### YouTube says account not authorized
- Wait 15 minutes for changes to propagate
- Delete token.pickle and re-authorize
- Check that your Google account has access to YouTube

## API Quotas

YouTube API has quotas for free tier:

- **Units per day**: 10,000
- **Each upload uses**: ~1,500 units
- **Max uploads per day**: ~6 uploads

Your bot uploads every 30 minutes = 48 uploads/day maximum, which exceeds free tier.

### Increase Quotas (Optional)

1. Go to "APIs & Services" → "Quotas"
2. Find "YouTube Data API v3"
3. Click it
4. Click the edit icon
5. Adjust quotas (you may need billing setup)

Or: Use longer intervals (every 4+ hours instead of 30 minutes)

## Security Notes

1. **Keep credentials safe**: Never share `client_secret.json` or `token.pickle`
2. **Don't commit to git**: These files are in `.gitignore`
3. **Limited scope**: This app only has permission to upload videos
4. **Token auto-refresh**: Bot will refresh credentials automatically

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Still getting auth error? | `del token.pickle` then run bot again |
| API disabled? | Go to APIs & Services > Library, search & enable YouTube Data API v3 |
| Redirect error? | Make sure port 8080 is available (not used by other app) |
| Wrong project? | Delete old credentials and download new ones from correct project |

## Did It Work?

Your setup is complete when:
✓ `client_secret.json` is in project directory
✓ First run opened browser for authorization
✓ `token.pickle` was created
✓ Bot started and says "YouTube API client initialized"

## Next Steps

Once API is configured:
1. Set your Instagram username
2. Run the bot: `python bot.py`
3. Watch for first upload!

---

**Got stuck?** 
- Check bot.log for detailed error messages
- Run test_setup.py to diagnose issues: `python test_setup.py`
- Review README.md troubleshooting section
