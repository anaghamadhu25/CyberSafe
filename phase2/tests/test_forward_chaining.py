
from phase2.engine.forward_chaining import forward_chain
from phase2.knowledge_base.rules import Rule


def test_forward_chain_infers_phishing():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test"),
        ("requests_password", "email_test")
    ]

    all_facts, inferred_facts = forward_chain(facts)

    assert ("potentially_phishing", "email_test") in all_facts
    assert ("potentially_phishing", "email_test") in inferred_facts


def test_forward_chain_does_not_infer_with_missing_condition():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test")
    ]

    all_facts, inferred_facts = forward_chain(facts)

    assert ("potentially_phishing", "email_test") not in all_facts
    assert inferred_facts == []


def test_forward_chain_does_not_duplicate_facts():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test"),
        ("requests_password", "email_test"),
        ("potentially_phishing", "email_test")
    ]

    all_facts, inferred_facts = forward_chain(facts)

    assert all_facts.count(("potentially_phishing", "email_test")) == 1
    assert ("potentially_phishing", "email_test") not in inferred_facts


def test_forward_chain_with_empty_facts():
    all_facts, inferred_facts = forward_chain([], [])

    assert all_facts == []
    assert inferred_facts == []


def test_forward_chain_returns_original_and_inferred_facts():
    facts = [
        ("unknown_sender", "email_test"),
        ("contains_suspicious_link", "email_test"),
        ("requests_password", "email_test")
    ]

    all_facts, inferred_facts = forward_chain(facts)

    for fact in facts:
        assert fact in all_facts

    assert len(inferred_facts) > 0
