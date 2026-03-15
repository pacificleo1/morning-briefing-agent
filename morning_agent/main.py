#!/usr/bin/env python3
"""Morning Summary Agent — fetches calendar, weather, and stock data,
generates a summary with Claude, and emails it."""

import os
import json
import datetime
from dotenv import load_dotenv
import anthropic

from calendar_api import get_todays_events
from weather import get_bangalore_weather
from stocks import get_paytm_stock
from email_sender import send_email

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


def collect_data():
    """Gather raw data from all sources."""
    print("Fetching calendar events...")
    calendar = get_todays_events()

    print("Fetching Bangalore weather...")
    weather = get_bangalore_weather()

    print("Fetching Paytm stock price...")
    stock = get_paytm_stock()

    return {
        "date": datetime.date.today().strftime("%A, %B %d, %Y"),
        "calendar_events": calendar,
        "weather": weather,
        "stock": stock,
    }


def generate_summary(data: dict) -> str:
    """Use Claude to generate a friendly morning briefing."""
    client = anthropic.Anthropic()

    prompt = f"""You are a personal morning briefing assistant. Based on the raw data below,
write a concise, friendly morning summary email in HTML format.

Structure it with these sections:
1. A warm greeting with today's date
2. Calendar — list today's events with times, or say "No meetings today" if empty
3. Weather in Bangalore — temperature, conditions, and a short suggestion (umbrella? sunscreen?)
4. Paytm Stock — current price, daily change %, and a one-line market note

Keep it brief and scannable. Use simple inline CSS for styling (light background, readable fonts).
Do not include <html>/<head>/<body> tags — just the inner HTML content.

Raw data:
{json.dumps(data, indent=2, default=str)}"""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text


def main():
    print("=== Morning Summary Agent ===\n")

    data = collect_data()

    for key, value in data.items():
        if isinstance(value, dict) and "error" in value:
            print(f"  WARNING: {key} failed — {value['error']}")

    print("\nGenerating summary with Claude...")
    html_summary = generate_summary(data)

    subject = f"Good Morning! Your Briefing for {data['date']}"
    print(f"\nSending email: {subject}")
    send_email(subject, html_summary)

    print("\nDone!")


if __name__ == "__main__":
    main()
