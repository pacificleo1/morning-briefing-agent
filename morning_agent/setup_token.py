#!/usr/bin/env python3
"""One-time setup script to generate a Google Calendar OAuth token.

Run this locally (requires a browser) to authenticate with Google Calendar.
It outputs the token JSON that you need to store as a GitHub Actions secret.

Usage:
    python3 setup_token.py

Prerequisites:
    1. Download credentials.json from Google Cloud Console
       (APIs & Services → Credentials → OAuth 2.0 Client ID → Desktop App)
    2. Place it in this directory (morning_agent/)
    3. Run this script — it opens a browser for Google login
    4. Copy the output and save it as the GOOGLE_CALENDAR_TOKEN secret in GitHub
"""

import os
import json
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
CREDENTIALS_PATH = os.path.join(os.path.dirname(__file__), "credentials.json")


def main():
    if not os.path.exists(CREDENTIALS_PATH):
        print("ERROR: credentials.json not found in this directory.")
        print("Download it from Google Cloud Console:")
        print("  APIs & Services → Credentials → Create OAuth 2.0 Client ID (Desktop App)")
        return

    flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
    creds = flow.run_local_server(port=0)

    token_json = creds.to_json()

    # Also save locally for development use
    token_path = os.path.join(os.path.dirname(__file__), "token.json")
    with open(token_path, "w") as f:
        f.write(token_json)
    print(f"Token saved locally to {token_path}\n")

    print("=" * 60)
    print("Copy the entire JSON below and save it as a GitHub secret")
    print("named GOOGLE_CALENDAR_TOKEN:")
    print("=" * 60)
    print(token_json)
    print("=" * 60)


if __name__ == "__main__":
    main()
