
import re
from urllib.parse import urlparse

from phase2.knowledge_base.trusted_senders import TRUSTED_SENDERS


PASSWORD_PATTERNS = [
    r"\benter your password\b",
    r"\bprovide your password\b",
    r"\bconfirm your password\b",
    r"\bverify your password\b",
    r"\bshare your password\b",
    r"\breset your password\b",
]

SUSPICIOUS_URL_SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co",
    "is.gd", "cutt.ly", "shorturl.at"
}


def extract_urls(text):
    return re.findall(
        r"https?://[^\s<>\"']+|www\.[^\s<>\"']+",
        text,
        re.IGNORECASE
    )


def requests_password(text):
    return any(
        re.search(pattern, text, re.IGNORECASE)
        for pattern in PASSWORD_PATTERNS
    )


def contains_suspicious_link(text):
    for url in extract_urls(text):
        if url.lower().startswith("www."):
            url = "http://" + url

        try:
            parsed = urlparse(url)
            domain = (parsed.hostname or "").lower()

            if domain in SUSPICIOUS_URL_SHORTENERS:
                return True

            if parsed.scheme == "http":
                return True

            if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", domain):
                return True

        except ValueError:
            continue

    return False


def analyze_email(email_text, sender_email):
    facts = []
    email_id = "user_email"

    sender_email = sender_email.strip().lower()

    if sender_email and sender_email not in {
        address.lower() for address in TRUSTED_SENDERS
    }:
        facts.append(("unknown_sender", email_id))

    if contains_suspicious_link(email_text):
        facts.append(("contains_suspicious_link", email_id))

    if requests_password(email_text):
        facts.append(("requests_password", email_id))

    return facts
