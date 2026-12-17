"""Thin wrappers around the official Google Calendar and Gmail APIs.

Safety rules live here, at the lowest level, so no prompt can get around them:

* there is no delete method and no way to answer or decline an invitation
* `move_event` refuses events I didn't create, or that have other attendees,
  unless the caller passes approved=True (which the agent only does after I
  typed 'y' in the terminal)
* Gmail is opened with the read-only scope
"""

from __future__ import annotations

import base64
import html as html_lib
import re
from datetime import datetime, timedelta
from pathlib import Path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from .config import PROJECT_DIR, Config
from .models import Category, Item, parse_tags

SCOPES = [
    "https://www.googleapis.com/auth/calendar.events",  # read + edit events (no calendar admin)
    "https://www.googleapis.com/auth/gmail.readonly",   # Gmail is never changed
]
CREDENTIALS_PATH = PROJECT_DIR / "credentials.json"  # OAuth client, downloaded from Google Cloud
TOKEN_PATH = PROJECT_DIR / "token.json"              # created after the first sign-in

CATEGORY_KEY = "calendarAgentCategory"  # stored in the event's private extended properties

BOOKING_TYPES = {"fromGmail", "outOfOffice"}       # busy, never moved
IGNORED_TYPES = {"workingLocation", "birthday"}     # not real commitments


def get_credentials(credentials_path: Path = CREDENTIALS_PATH, token_path: Path = TOKEN_PATH) -> Credentials:
    """Load the saved token, refresh it, or run the browser sign-in once."""
    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError:
                # in "Testing" mode Google expires the sign-in after 7 days: sign in again
                creds = None
        if not creds or not creds.valid:
            if not credentials_path.exists():
                raise FileNotFoundError(
                    f"{credentials_path.name} not found. See 'Google OAuth setup' in the README."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json())
    return creds


def _parse_time(value: dict) -> datetime | None:
    """Google gives {'dateTime': ...} for timed events and {'date': ...} for all-day ones."""
    if "dateTime" in value:
        return datetime.fromisoformat(value["dateTime"])
    return None


def event_to_item(event: dict) -> Item | None:
    """Convert a Calendar API event to an Item. All-day, free and declined events are skipped."""
    start, end = _parse_time(event.get("start", {})), _parse_time(event.get("end", {}))
    event_type = event.get("eventType", "default")
    is_booking = event_type in BOOKING_TYPES
    if start is None or end is None or event_type in IGNORED_TYPES:
        return None
    # "free" events don't block time, except bookings: Google marks flights from Gmail as free
    if event.get("transparency") == "transparent" and not is_booking:
        return None
    attendees = event.get("attendees", [])
    me = next((a for a in attendees if a.get("self")), None)
    if me and me.get("responseStatus") == "declined":
        return None
    title, description = event.get("summary", "(no title)"), event.get("description", "")
    tags = parse_tags(title, description) | ({"keep"} if is_booking else set())
    category = event.get("extendedProperties", {}).get("private", {}).get(CATEGORY_KEY)
    category = category or next((t for t in ("work", "course", "personal") if t in tags), None)
    location = event.get("location", "")
    if not location and event.get("hangoutLink"):
        location = "Google Meet (online)"
    return Item(
        id=event["id"], title=title, start=start, end=end, location=location,
        category=Category.parse(category), category_known=category is not None, description=description,
        created_by_me=bool(event.get("creator", {}).get("self")) and bool(event.get("organizer", {}).get("self", True)),
        other_attendees=sum(1 for a in attendees if not a.get("self") and not a.get("resource")),
        tags=frozenset(tags),
        is_booking=is_booking,
        # the agent stores deadlines as 0-minute events titled "Deadline: ..."
        is_deadline=start == end or title.lower().startswith("deadline:"),
    )


class CalendarClient:
    def __init__(self, cfg: Config, creds: Credentials):
        self.cfg = cfg
        self.api = build("calendar", "v3", credentials=creds, cache_discovery=False)

    def list_events(self, start: datetime, end: datetime) -> list[dict]:
        events, page = [], None
        while True:
            resp = self.api.events().list(
                calendarId=self.cfg.calendar_id, timeMin=start.isoformat(), timeMax=end.isoformat(),
                singleEvents=True, orderBy="startTime", pageToken=page, maxResults=250,
            ).execute()
            events += resp.get("items", [])
            page = resp.get("nextPageToken")
            if not page:
                return events

    def list_items(self, days: int, now: datetime | None = None) -> list[Item]:
        now = now or datetime.now(self.cfg.tz)
        return [i for e in self.list_events(now, now + timedelta(days=days)) if (i := event_to_item(e))]

    def move_event(self, event_id: str, new_start: datetime, new_end: datetime, approved: bool = False) -> dict:
        """Change an event's times. Returns the event as it was before the change."""
        event = self.api.events().get(calendarId=self.cfg.calendar_id, eventId=event_id).execute()
        item = event_to_item(event)
        if item is None:
            raise ValueError("Only timed events can be moved.")
        if item.is_booking:
            raise PermissionError(f"'{item.title}' is a booking (flight, reservation or out of office); it is never moved.")
        if not event.get("organizer", {}).get("self", True):
            raise PermissionError(f"'{item.title}' is organised by someone else; ask the organiser to move it.")
        if not (item.created_by_me and item.other_attendees == 0) and not approved:
            raise PermissionError(f"'{item.title}' needs your approval before it can be moved.")
        tz = self.cfg.timezone
        self.api.events().patch(
            calendarId=self.cfg.calendar_id, eventId=event_id,
            body={"start": {"dateTime": new_start.isoformat(), "timeZone": tz},
                  "end": {"dateTime": new_end.isoformat(), "timeZone": tz}},
            # other attendees (only possible after my yes) get Google's update email
            sendUpdates="all" if item.other_attendees else "none",
        ).execute()
        return event

    def create_event(self, item: Item) -> str:
        """Add a new item to the calendar. Returns the new event id."""
        tz = self.cfg.timezone
        body = {
            "summary": item.title, "description": item.description, "location": item.location,
            "start": {"dateTime": item.start.isoformat(), "timeZone": tz},
            "end": {"dateTime": item.end.isoformat(), "timeZone": tz},
            "extendedProperties": {"private": {CATEGORY_KEY: item.category.name.lower()}},
        }
        created = self.api.events().insert(calendarId=self.cfg.calendar_id, body=body, sendUpdates="none").execute()
        return created["id"]


# Words that mark an invitation, appointment or deadline, in English and Dutch.
# Matched against the subject; .ics attachments are always included.
SCAN_KEYWORDS = [
    # English
    "invitation", "invite", "appointment", "deadline", "due", '"submit by"', "reminder",
    "confirmation", "booking", "scheduled",
    # Dutch
    "uitnodiging", "afspraak", "afspraakbevestiging", "herinnering", "bevestiging",
    "uiterlijk", "inleveren", "deadline", "installatie", "levering", "bezorging", "planning",
]


def build_scan_query(days: int, keywords: list[str] = SCAN_KEYWORDS) -> str:
    words = " OR ".join(dict.fromkeys(keywords))  # keep order, drop duplicates
    return f"newer_than:{days}d -in:sent -in:chats (filename:ics OR subject:({words}))"


def message_text(payload: dict, max_chars: int = 4000) -> str:
    """Plain text of an email body: the text/plain part, or text/html with tags removed."""
    plain, html = [], []

    def walk(part: dict) -> None:
        data = part.get("body", {}).get("data")
        if data:
            text = base64.urlsafe_b64decode(data + "=" * (-len(data) % 4)).decode("utf-8", "replace")
            (plain if part.get("mimeType") == "text/plain" else html if part.get("mimeType") == "text/html" else []).append(text)
        for sub in part.get("parts", []):
            walk(sub)

    walk(payload)
    if plain:
        text = "\n".join(plain)
    else:
        text = re.sub(r"<(script|style).*?</\1>", " ", "\n".join(html), flags=re.S | re.I)
        text = html_lib.unescape(re.sub(r"<[^>]+>", " ", text))
    text = re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n\n", text)).strip()
    return text[:max_chars] + (" …[truncated]" if len(text) > max_chars else "")


class GmailClient:
    """Read-only access to Gmail: a keyword scan, a free search, and reading one message."""

    def __init__(self, creds: Credentials):
        self.api = build("gmail", "v1", credentials=creds, cache_discovery=False)

    def _summaries(self, query: str, limit: int) -> list[dict]:
        resp = self.api.users().messages().list(userId="me", q=query, maxResults=limit).execute()
        found = []
        for ref in resp.get("messages", []):
            msg = self.api.users().messages().get(
                userId="me", id=ref["id"], format="metadata", metadataHeaders=["Subject", "From", "Date"],
            ).execute()
            headers = {h["name"]: h["value"] for h in msg.get("payload", {}).get("headers", [])}
            found.append({"id": ref["id"], "from": headers.get("From", ""), "date": headers.get("Date", ""),
                          "subject": headers.get("Subject", ""), "snippet": msg.get("snippet", "")})
        return found

    def scan(self, days: int = 14, limit: int = 30) -> list[dict]:
        """Recent emails whose subject looks like an invitation or deadline (English or Dutch)."""
        return self._summaries(build_scan_query(days), limit)

    def search(self, query: str, limit: int = 10) -> list[dict]:
        """Any Gmail search, e.g. a company name or 'from:example.nl newer_than:6m'."""
        return self._summaries(f"{query} -in:chats", limit)

    def read(self, message_id: str, max_chars: int = 4000) -> dict:
        msg = self.api.users().messages().get(userId="me", id=message_id, format="full").execute()
        payload = msg.get("payload", {})
        headers = {h["name"]: h["value"] for h in payload.get("headers", [])}
        return {"id": message_id, "from": headers.get("From", ""), "date": headers.get("Date", ""),
                "subject": headers.get("Subject", ""), "body": message_text(payload, max_chars)}
