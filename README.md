# Morning Briefing Agent

A daily morning briefing agent that reads your Google Calendar, fetches Bangalore weather and Paytm stock data, generates a summary using Claude, and emails it to you at 7 AM IST — hosted on GitHub Actions (runs even when your machine is off).

## What You Get

Every morning at 7 AM IST, an email with:
- Today's calendar events (times, locations)
- Bangalore weather (temperature, conditions, suggestions)
- Paytm stock price (current price, daily change %)

## Setup

### 1. Google Cloud Console (one-time)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a project (or use an existing one)
3. Enable the **Google Calendar API**
4. Go to **APIs & Services → Credentials**
5. Create an **OAuth 2.0 Client ID** (type: Desktop App)
6. Download the JSON file and save it as `morning_agent/credentials.json`

### 2. Generate Google Calendar Token (one-time, local)

```bash
cd morning_agent
pip install -r requirements.txt
python3 setup_token.py
```

This opens a browser for Google login. After authorizing, it prints a JSON token — copy it for the next step.

### 3. Get Your Other API Keys

| Key | Where to get it |
|-----|-----------------|
| `ANTHROPIC_API_KEY` | [console.anthropic.com](https://console.anthropic.com/) |
| `OPENWEATHER_API_KEY` | [openweathermap.org/api](https://openweathermap.org/api) (free tier) |
| `GMAIL_APP_PASSWORD` | Google Account → Security → 2-Step Verification → App Passwords |

### 4. Push to GitHub & Configure Secrets

1. Create a GitHub repository and push this code
2. Go to **Settings → Secrets and variables → Actions**
3. Add these repository secrets:

| Secret Name | Value |
|-------------|-------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key |
| `OPENWEATHER_API_KEY` | Your OpenWeatherMap API key |
| `GMAIL_ADDRESS` | Your Gmail address |
| `GMAIL_APP_PASSWORD` | Your Gmail app-specific password |
| `GOOGLE_CALENDAR_TOKEN` | The JSON output from `setup_token.py` |

### 5. Test It

Go to **Actions → Morning Briefing → Run workflow** to trigger a manual run and verify everything works.

## Local Development

```bash
cd morning_agent
cp .env.example .env
# Fill in your credentials in .env
python3 main.py
```

## Token Refresh

The Google Calendar OAuth token includes a refresh token, so GitHub Actions will automatically refresh it when it expires. If the token ever stops working, re-run `setup_token.py` locally and update the `GOOGLE_CALENDAR_TOKEN` secret.

## Project Structure

```
morning_agent/
├── main.py           # Orchestrator: collect → summarize → email
├── calendar_api.py   # Google Calendar API (supports env var tokens)
├── weather.py        # OpenWeatherMap API (Bangalore)
├── stocks.py         # Yahoo Finance (PAYTM.NS)
├── email_sender.py   # Gmail SMTP
├── setup_token.py    # One-time OAuth setup helper
├── requirements.txt  # Python dependencies
└── .env.example      # Environment variable template
.github/workflows/
└── morning-briefing.yml  # GitHub Actions cron job (7 AM IST)
```
