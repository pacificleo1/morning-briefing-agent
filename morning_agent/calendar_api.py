import os
import json
import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
TOKEN_PATH = os.path.join(os.path.dirname(__file__), "token.json")
CREDENTIALS_PATH = os.path.join(os.path.dirname(__file__), "credentials.json")


def get_calendar_service():
    """Build Google Calendar service, supporting both local files and env vars."""
    from googleapiclient.discovery import build

    creds = None

    # Try loading token from env var first (for hosted/CI environments)
    token_json = os.environ.get("GOOGLE_CALENDAR_TOKEN")
    if token_json:
        creds = Credentials.from_authorized_user_info(json.loads(token_json), SCOPES)
    elif os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            # Persist refreshed token back to env-compatible format
            _save_token(creds)
        else:
            # Interactive OAuth — only works locally
            cred_json = os.environ.get("GOOGLE_CALENDAR_CREDENTIALS")
            if cred_json:
                flow = InstalledAppFlow.from_client_config(
                    json.loads(cred_json), SCOPES
                )
            elif os.path.exists(CREDENTIALS_PATH):
                flow = InstalledAppFlow.from_client_secrets_file(
                    CREDENTIALS_PATH, SCOPES
                )
            else:
                raise FileNotFoundError(
                    "No Google Calendar credentials found. "
                    "Set GOOGLE_CALENDAR_CREDENTIALS env var or place credentials.json in morning_agent/"
                )
            creds = flow.run_local_server(port=0)
            _save_token(creds)

    return build("calendar", "v3", credentials=creds)


def _save_token(creds):
    """Save token to local file (for development)."""
    with open(TOKEN_PATH, "w") as f:
        f.write(creds.to_json())


def get_todays_events():
    """Fetch today's events from Google Calendar (IST timezone)."""
    try:
        service = get_calendar_service()
        tz = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
        now = datetime.datetime.now(tz)
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = start_of_day + datetime.timedelta(days=1)

        events_result = service.events().list(
            calendarId="primary",
            timeMin=start_of_day.isoformat(),
            timeMax=end_of_day.isoformat(),
            singleEvents=True,
            orderBy="startTime",
        ).execute()

        events = events_result.get("items", [])
        parsed = []
        for event in events:
            start = event["start"].get("dateTime", event["start"].get("date"))
            end = event["end"].get("dateTime", event["end"].get("date"))
            parsed.append({
                "summary": event.get("summary", "No title"),
                "start": start,
                "end": end,
                "location": event.get("location", ""),
            })
        return parsed
    except FileNotFoundError as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": str(e)}
