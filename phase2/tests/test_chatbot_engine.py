from phase2.engine.chatbot_engine import process_user_input


def test_phishing_query():
    result = process_user_input("What is phishing?")

    assert result["intent"] == "phishing_definition"
    assert result["knowledge"] is not None
    assert "definition" in result["knowledge"]


def test_password_security_query():
    result = process_user_input("How can I create a strong password?")

    assert result["intent"] == "password_security"
    assert result["knowledge"] is not None


def test_unknown_query():
    result = process_user_input("Tell me about cooking recipes")

    assert result["knowledge"] is None