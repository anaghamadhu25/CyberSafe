from phase2.engine.knowledge_retrieval import retrieve_knowledge


def test_retrieve_phishing_knowledge():
    result = retrieve_knowledge("phishing")

    assert result is not None
    assert "definition" in result
    assert "prevention" in result


def test_retrieve_password_security_knowledge():
    result = retrieve_knowledge("password_security")

    assert result is not None
    assert "definition" in result
    assert "prevention" in result


def test_retrieve_unknown_intent():
    result = retrieve_knowledge("unknown")

    assert result is None


def test_retrieve_nonexistent_topic():
    result = retrieve_knowledge("nonexistent_topic")

    assert result is None