def is_out_of_scope(text):
    unrelated_keywords = ["joke", "recipe", "weather", "movie", "football"]

    for word in unrelated_keywords:
        if word in text:
            return True

    return False

def recognize_intent(user_input):
    text = user_input.lower()

    # Greeting
    if ("hello" in text.split() or "hi" in text.split()
            or "good morning" in text
            or "good afternoon" in text):
        return "greeting"

    # Goodbye
    elif "bye" in text or "goodbye" in text:
        return "goodbye"

    # Two-factor authentication
    elif "two-factor" in text or "2fa" in text or "two factor" in text:
        return "two_factor_authentication"

    # Ransomware
    elif "ransomware" in text:
        return "ransomware"

    elif "detect phishing" in text or "identify phishing" in text or "spot phishing" in text:
        return "phishing_detection"

    # Phishing
    elif "phishing" in text:
        return "phishing_definition"

    # Password security
    elif "password" in text:
        return "password_security"

    # Malware
    elif "malware" in text:
        return "malware_definition"

    # Why explanation
    elif "why" in text or "explain" in text:
        return "why_explanation"

    # URL safety
    elif "url" in text or "link" in text or "website" in text:
        return "url_safety"

    # Scam response
    elif "scam" in text or "scammed" in text:
        return "scam_response"

    # Account protection
    elif "account" in text:
        return "account_protection"

    # Data privacy
    elif "privacy" in text or "personal data" in text:
        return "data_privacy"

    # Social engineering
    elif "social engineering" in text:
        return "social_engineering"

    elif is_out_of_scope(text):
        return "out_of_scope"

    # Unknown intent
    return "unknown"


# Test cases
print(recognize_intent("Hello"))
print(recognize_intent("Goodbye"))
print(recognize_intent("What is phishing?"))
print(recognize_intent("Good morning"))
print(recognize_intent("How do I create a strong password?"))
print(recognize_intent("What is two-factor authentication?"))
print(recognize_intent("What is 2FA?"))
print(recognize_intent("What is malware?"))
print(recognize_intent("What is ransomware?"))
print(recognize_intent("Is this URL safe?"))
print(recognize_intent("Can I trust this link?"))
print(recognize_intent("I think I got scammed"))
print(recognize_intent("What should I do if I see a scam?"))
print(recognize_intent("How can I protect my account?"))
print(recognize_intent("How can I protect my personal data?"))
print(recognize_intent("What is social engineering?"))
print(recognize_intent("Why is this website unsafe?"))
print(recognize_intent("Explain this rule"))
print(recognize_intent("Good afternoon"))
print(recognize_intent("How can I detect phishing?"))
print(recognize_intent("How can I spot phishing?"))
print(recognize_intent("Tell me a joke"))
print(recognize_intent("Give me a recipe"))
print(recognize_intent("asdfgh"))