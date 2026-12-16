
import re


def contains_keyword(text, keyword):
    text = text.lower()
    keyword = keyword.lower()

    pattern = r"\b" + re.escape(keyword) + r"\b"
    return re.search(pattern, text) is not None


def is_out_of_scope(text):
    unrelated_keywords = ["joke", "recipe", "weather", "movie", "football"]

    for word in unrelated_keywords:
        if contains_keyword(text, word):
            return True

    return False


def recognize_intent(user_input):
    text = user_input.lower()

    # Greeting
    if (contains_keyword(text, "hello")
            or contains_keyword(text, "hi")
            or "good morning" in text
            or "good afternoon" in text):
        return "greeting"

    # Goodbye
    elif contains_keyword(text, "bye") or contains_keyword(text, "goodbye"):
        return "goodbye"

    # Two-factor authentication
    elif ("two-factor" in text
          or "2fa" in text
          or "two factor" in text):
        return "two_factor_authentication"

    # Ransomware
    elif contains_keyword(text, "ransomware"):
        return "ransomware"

    # Phishing detection
    elif ("detect phishing" in text
          or "identify phishing" in text
          or "spot phishing" in text):
        return "phishing_detection"

    # Phishing definition
    elif contains_keyword(text, "phishing"):
        return "phishing_definition"

    # Password security
    elif contains_keyword(text, "password"):
        return "password_security"

    # Malware definition
    elif contains_keyword(text, "malware"):
        return "malware_definition"

    # Why explanation
    elif contains_keyword(text, "why") or contains_keyword(text, "explain"):
        return "why_explanation"

    # URL safety
    elif (contains_keyword(text, "url")
          or contains_keyword(text, "link")
          or contains_keyword(text, "website")):
        return "url_safety"

    # Scam response
    elif (contains_keyword(text, "scam")
          or contains_keyword(text, "scammed")):
        return "scam_response"

    # Account protection
    elif (contains_keyword(text, "account")
          or contains_keyword(text, "accounts")):
        return "account_protection"

    # Data privacy
    elif "privacy" in text or "personal data" in text:
        return "data_privacy"

    # Social engineering
    elif "social engineering" in text:
        return "social_engineering"

    # Out-of-scope
    elif is_out_of_scope(text):
        return "out_of_scope"

    # Unknown intent
    return "unknown"
