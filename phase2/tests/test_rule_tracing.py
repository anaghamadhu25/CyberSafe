
from phase2.engine.rule_tracing import trace_inference


def test_trace_phishing_rule():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test"),
        ("requests_password", "email_test")
    ]

    conclusion = ("potentially_phishing", "email_test")

    traces = trace_inference(conclusion, facts)

    assert len(traces) > 0
    assert traces[0]["rule_id"] == "R1"
    assert traces[0]["conclusion"] == conclusion


def test_trace_contains_all_matched_conditions():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test"),
        ("requests_password", "email_test")
    ]

    traces = trace_inference(
        ("potentially_phishing", "email_test"),
        facts
    )

    conditions = traces[0]["conditions"]

    assert ("unknown_sender", "email_test") in conditions
    assert ("contains_suspicious_link", "email_test") in conditions
    assert ("requests_password", "email_test") in conditions


def test_trace_returns_empty_for_unmatched_conclusion():
    facts = [
        ("unknown_sender", "email_test")
    ]

    traces = trace_inference(
        ("potentially_phishing", "email_test"),
        facts
    )

    assert traces == []


def test_trace_explanation_is_available():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test"),
        ("requests_password", "email_test")
    ]

    traces = trace_inference(
        ("potentially_phishing", "email_test"),
        facts
    )

    assert traces[0]["explanation"]
    assert isinstance(traces[0]["explanation"], str)
