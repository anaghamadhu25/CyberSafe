
import phase2.chatbot.email_analyzer as email_analyzer


def test_unknown_sender_detected():
    facts = email_analyzer.analyze_email(
        "Hello, please check this message.",
        "unknown@example.com"
    )

    assert ("unknown_sender", "user_email") in facts


def test_trusted_sender_not_detected_as_unknown(monkeypatch):
    monkeypatch.setattr(
        email_analyzer,
        "TRUSTED_SENDERS",
        {"trusted@example.com"}
    )

    facts = email_analyzer.analyze_email(
        "Hello, please check this message.",
        "trusted@example.com"
    )

    assert ("unknown_sender", "user_email") not in facts


def test_suspicious_link_detected():
    facts = email_analyzer.analyze_email(
        "Click here: http://bit.ly/verify-account",
        ""
    )

    assert ("contains_suspicious_link", "user_email") in facts


def test_password_request_detected():
    facts = email_analyzer.analyze_email(
        "Please verify your password immediately.",
        ""
    )

    assert ("requests_password", "user_email") in facts


def test_all_phishing_indicators_detected():
    facts = email_analyzer.analyze_email(
        "Please verify your password at http://bit.ly/account",
        "unknown@example.com"
    )

    assert ("unknown_sender", "user_email") in facts
    assert ("contains_suspicious_link", "user_email") in facts
    assert ("requests_password", "user_email") in facts


def test_no_indicators_in_benign_email():
    facts = email_analyzer.analyze_email(
        "Hello, your appointment confirmation is ready.",
        ""
    )

    assert facts == []


def test_normal_https_link_not_flagged():
    facts = email_analyzer.analyze_email(
        "Visit https://example.com for more information.",
        ""
    )

    assert ("contains_suspicious_link", "user_email") not in facts
