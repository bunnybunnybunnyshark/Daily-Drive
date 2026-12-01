# DAILY DRIVE

A lightweight motivational email bot. It sends one rotating motivational quote and a short daily thought to your inbox every morning using GitHub Actions and Gmail SMTP.

## Features

- One email per day
- Rotating set of original motivational quotes
- Short reflection with each quote
- Runs in GitHub Actions; your computer does not need to stay on
- Can be triggered manually from the Actions tab

## Setup

### 1. Create a GitHub repository

Create a new repository named `daily-drive` and upload these project files.

### 2. Prepare Gmail

This project uses Gmail SMTP. For the sending Gmail account:

1. Turn on Google 2-Step Verification.
2. Create a Google App Password from your Google Account security settings.
3. Use that app password for the GitHub secret. Do not use your normal Gmail password.

Google may restrict App Password availability for some account types or security configurations.

### 3. Add GitHub Actions secrets

In your repository, open **Settings → Secrets and variables → Actions → New repository secret**.

Add these three secrets:

| Secret name | Value |
|---|---|
| `EMAIL_SENDER` | Gmail address that sends the email |
| `EMAIL_RECIPIENT` | Address that receives the email |
| `GMAIL_APP_PASSWORD` | Google App Password (16 characters; spaces may be omitted) |

Never put passwords or app passwords directly in code or commit them to GitHub.

### 4. Enable GitHub Actions

Open the repository's **Actions** tab and enable workflows if GitHub asks.

The workflow is scheduled for 12:00 UTC every day. That is approximately 7:00 AM Eastern during standard time and 8:00 AM Eastern during daylight time. GitHub scheduled runs can be delayed, so delivery is not guaranteed to the exact minute.

### 5. Test it

In **Actions → Daily Drive Email → Run workflow**, manually trigger a test. Check the inbox and spam folder.

## Customize

Edit `quotes.json` to add, remove, or change quotes. Each entry needs:

```json
{
  "quote": "Your original motivational quote.",
  "thought": "A short explanation or daily reflection."
}
```

The script selects a quote based on the calendar date, so a rerun on the same date sends the same quote.

## Run locally (optional)

Requires Python 3.10+ and environment variables:

```bash
export EMAIL_SENDER="your-sending-address@gmail.com"
export EMAIL_RECIPIENT="your-inbox@example.com"
export GMAIL_APP_PASSWORD="your-google-app-password"
python daily_drive.py
```

## Privacy and security

- Keep `GMAIL_APP_PASSWORD` in GitHub Actions Secrets.
- Never commit credentials, `.env` files, or private account information.
- Consider using a dedicated sending account.
# Daily-Drive
