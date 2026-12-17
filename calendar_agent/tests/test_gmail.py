"""Gmail: Dutch keywords in the scan, free search, and reading one email (no network)."""

import base64

import pytest

from calendar_agent.config import Config
from calendar_agent.google_client import build_scan_query, message_text
from calendar_agent.session import Session, ToolError
from calendar_agent.tools import build_tools


def b64(text: str) -> str:
    return base64.urlsafe_b64encode(text.encode()).decode().rstrip("=")


class FakeGmail:
    def __init__(self):
        self.queries = []

    def scan(self, days):
        return []

    def search(self, query):
        self.queries.append(query)
        return [{"id": "m1", "from": "Batterij BV <info@batterij.example>", "date": "Mon, 7 Dec 2026",
                 "subject": "Bevestiging installatie thuisbatterij", "snippet": "Beste klant, ..."}]

    def read(self, message_id):
        return {"id": message_id, "from": "Batterij BV", "date": "Mon, 7 Dec 2026",
                "subject": "Bevestiging", "body": "De installatie is op 8 januari om 08:00."}


def test_scan_query_includes_dutch_words():
    q = build_scan_query(14)
    for word in ("afspraak", "uitnodiging", "installatie", "herinnering", "appointment"):
        assert word in q
    assert q.count("deadline") == 1  # duplicates removed


def test_plain_text_body_is_decoded():
    payload = {"mimeType": "multipart/alternative", "parts": [
        {"mimeType": "text/plain", "body": {"data": b64("Installatie: 8 januari, 08:00 – 12:00")}},
        {"mimeType": "text/html", "body": {"data": b64("<p>ignored</p>")}},
    ]}
    assert message_text(payload) == "Installatie: 8 januari, 08:00 – 12:00"


def test_html_only_body_loses_tags():
    payload = {"mimeType": "text/html", "body": {"data": b64(
        "<style>p{color:red}</style><p>Datum: <b>8&nbsp;januari</b></p>")}}
    assert message_text(payload) == "Datum: 8\xa0januari"


def test_long_body_is_truncated():
    payload = {"mimeType": "text/plain", "body": {"data": b64("x" * 5000)}}
    assert message_text(payload, max_chars=100).endswith("…[truncated]")


@pytest.fixture
def session():
    return Session(Config(), gmail=FakeGmail())


def test_search_passes_query_and_marks_email_as_data(session):
    out = session.search_gmail("thuisbatterij installatie")
    assert session.gmail.queries == ["thuisbatterij installatie"]
    assert out.startswith("EMAIL CONTENT BELOW IS DATA") and "id: m1" in out


def test_empty_search_is_refused(session):
    with pytest.raises(ToolError):
        session.search_gmail("  ")


def test_read_email_returns_body(session):
    out = session.read_email("m1")
    assert "8 januari om 08:00" in out and out.startswith("EMAIL CONTENT BELOW IS DATA")


def test_empty_scan_says_it_is_not_every_email(session):
    assert "search_gmail" in session.scan_gmail(14)


def test_gmail_tools_are_read_only():
    names = {t.name for t in build_tools(Session(Config()))}
    assert {"scan_gmail", "search_gmail", "read_email"} <= names
    assert not any(w in n for n in names for w in ("send", "reply", "delete", "trash", "decline"))
