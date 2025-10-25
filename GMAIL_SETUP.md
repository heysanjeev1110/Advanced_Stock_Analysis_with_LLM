# Gmail MCP Setup Guide

## Overview

The Stock Technical Analysis Assistant uses Gmail MCP (Model Context Protocol) for sending analysis emails instead of traditional SMTP. This provides better security and integration with Gmail's API.

## Prerequisites

- Google account with Gmail
- Access to Google Cloud Console

## Step-by-Step Setup

### 1. Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Name it "Stock Analysis" or similar

### 2. Enable Gmail API

1. In the Google Cloud Console, navigate to **APIs & Services** > **Library**
2. Search for "Gmail API"
3. Click on **Gmail API**
4. Click **Enable**

### 3. Create OAuth 2.0 Credentials

1. Navigate to **APIs & Services** > **Credentials**
2. Click **Create Credentials** > **OAuth client ID**
3. If prompted, configure the OAuth consent screen:
   - User Type: **External** (for personal use)
   - App name: "Stock Analysis Assistant"
   - User support email: Your email
   - Developer contact: Your email
   - Click **Save and Continue**
   - Scopes: Add `https://www.googleapis.com/auth/gmail.send`
   - Click **Save and Continue**
   - Test users: Add your Gmail address
   - Click **Save and Continue**
4. Application type: **Desktop app**
5. Name: "Stock Analysis Client"
6. Click **Create**
7. Download the credentials JSON file
8. Rename it to `credentials.json`
9. Place it in the project directory

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Required packages:
- google-auth
- google-auth-oauthlib
- google-auth-httplib2
- google-api-python-client

### 5. First-Time Authentication

When you first run the application, it will:

1. Open a browser window for OAuth consent
2. Sign in with your Google account
3. Grant permissions for Gmail
4. Automatically save the token to `token.json`

The token is then reused for subsequent runs.

### 6. File Structure

After setup, you should have:

```
.
├── credentials.json      # OAuth credentials (from Google Cloud)
├── token.json           # OAuth token (auto-generated)
├── .env                 # Environment configuration
└── ...
```

## Configuration

Update `.env` file:

```env
GMAIL_CREDS_FILE=credentials.json
GMAIL_TOKEN_PATH=token.json
```

Update `config.yaml`:

```yaml
email:
  recipient: heysanjeev1110@gmail.com
  subject: Summary of Issue Analysis done now
  gmail_creds_file: credentials.json
  gmail_token_path: token.json
```

## Troubleshooting

### Issue: "credentials.json not found"

**Solution:** Download OAuth credentials from Google Cloud Console

### Issue: "Token expired"

**Solution:** Delete `token.json` and restart the app to re-authenticate

### Issue: "Access denied"

**Solution:** 
1. Check if Gmail API is enabled
2. Verify OAuth consent screen is configured
3. Add your email as a test user

### Issue: "Insufficient permissions"

**Solution:** Make sure these scopes are enabled:
- `https://www.googleapis.com/auth/gmail.send`
- `https://www.googleapis.com/auth/gmail.readonly`
- `https://www.googleapis.com/auth/gmail.modify`

## Security Notes

- ⚠️ **Never commit `credentials.json` or `token.json` to version control**
- ✅ Both files are already in `.gitignore`
- ✅ Tokens are stored locally only
- ✅ Each app user needs their own credentials

## Testing

Test Gmail MCP functionality:

```python
from gmail_server import GmailService

service = GmailService('credentials.json', 'token.json')
result = await service.send_email(
    to='test@example.com',
    subject='Test',
    message='Test message'
)
print(result)
```

## Gmail MCP Tools

The integration provides these capabilities:

- **send_email**: Send analysis reports
- **get_unread_emails**: Retrieve unread emails
- **read_email**: Read specific email content
- **trash_email**: Move emails to trash
- **open_email**: Generate email URLs

## Migration from SMTP

If you were using SMTP before:

1. Download OAuth credentials (see steps above)
2. Update `act.py` (already done)
3. Restart the application
4. Authenticate on first run

No changes needed to the analysis workflow - emails work the same way!

## Support

For issues:
1. Check logs in `logs/stock_analysis.log`
2. Verify credentials.json exists
3. Check token.json is valid
4. Review Google Cloud Console for API status

