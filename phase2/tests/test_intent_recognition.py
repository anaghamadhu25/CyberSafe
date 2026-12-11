
from phase2.chatbot.intent_recognition import recognize_intent, contains_keyword


def test_greeting():
    assert recognize_intent("Hello") == "greeting"
    assert recognize_intent("Good morning") == "greeting"


def test_goodbye():
    assert recognize_intent("Goodbye") == "goodbye"


def test_phishing():
    assert recognize_intent("What is phishing?") == "phishing_definition"
    assert recognize_intent("How can I detect phishing?") == "phishing_detection"


def test_password_security():
    assert recognize_intent("How do I create a strong password?") == "password_security"


def test_two_factor_authentication():
    assert recognize_intent("What is 2FA?") == "two_factor_authentication"


def test_malware():
    assert recognize_intent("What is malware?") == "malware_definition"


def test_ransomware():
    assert recognize_intent("What is ransomware?") == "ransomware"


def test_url_safety():
    assert recognize_intent("Is this URL safe?") == "url_safety"


def test_scam_response():
    assert recognize_intent("I think I got scammed") == "scam_response"


def test_account_protection():
    assert recognize_intent("How can I protect my account?") == "account_protection"


def test_data_privacy():
    assert recognize_intent("How can I protect my personal data?") == "data_privacy"


def test_social_engineering():
    assert recognize_intent("What is social engineering?") == "social_engineering"


def test_why_explanation():
    assert recognize_intent("Why is this website unsafe?") == "why_explanation"


def test_out_of_scope():
    assert recognize_intent("Tell me a joke") == "out_of_scope"
    assert recognize_intent("Give me a recipe") == "out_of_scope"


def test_unknown():
    assert recognize_intent("asdfgh") == "unknown"
    assert recognize_intent("") == "unknown"


def test_keyword_helper():
    assert contains_keyword("Hi there", "hi") is True
    assert contains_keyword("What is phishing?", "hi") is False
    assert contains_keyword("This is a scam", "scam") is True
