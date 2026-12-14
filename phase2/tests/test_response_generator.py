from phase2.engine.response_generator import generate_response


def test_generate_phishing_response():
    knowledge = {
        "definition": "Phishing is a cyberattack.",
        "prevention": [
            "Verify links before clicking.",
            "Avoid suspicious emails."
        ]
    }

    response = generate_response("phishing_definition", knowledge)

    assert "Phishing is a cyberattack." in response
    assert "Prevention:" in response
    assert "Verify links before clicking." in response


def test_generate_greeting_response():
    response = generate_response("greeting", None)

    assert "Hello!" in response
    assert "CyberSafe AI" in response


def test_generate_goodbye_response():
    response = generate_response("goodbye", None)

    assert "Goodbye!" in response


def test_generate_unknown_response():
    response = generate_response("unknown", None)

    assert "couldn't understand" in response


def test_generate_response_without_knowledge():
    response = generate_response("phishing_definition", None)

    assert "couldn't find relevant" in response