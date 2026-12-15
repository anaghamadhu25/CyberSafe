
from phase2.chatbot.dialogue_manager import DialogueManager


def test_start_phishing_flow():
    manager = DialogueManager()

    response = manager.handle_message(
        "Detect phishing",
        lambda message: "Fallback response"
    )

    assert manager.active_flow == "phishing"
    assert "unknown or unfamiliar" in response


def test_invalid_answer_does_not_advance():
    manager = DialogueManager()
    manager.start_phishing_flow()

    response = manager.process_answer("maybe")

    assert response == "Please answer yes or no."
    assert len(manager.answers) == 0


def test_follow_up_questions_in_order():
    manager = DialogueManager()
    manager.start_phishing_flow()

    response1 = manager.process_answer("yes")
    assert "suspicious link" in response1

    response2 = manager.process_answer("yes")
    assert "password" in response2


def test_all_three_indicators_infer_phishing():
    manager = DialogueManager()
    manager.start_phishing_flow()

    manager.process_answer("yes")
    manager.process_answer("yes")
    response = manager.process_answer("yes")

    assert "Multiple phishing indicators" in response
    assert "Conclusion:" in response
    assert "Rule applied: R1" in response
    assert manager.active_flow is None
    assert manager.answers == {}


def test_one_no_prevents_phishing_conclusion():
    manager = DialogueManager()
    manager.start_phishing_flow()

    manager.process_answer("yes")
    manager.process_answer("no")
    response = manager.process_answer("yes")

    assert "rule was not satisfied" in response
    assert "does not prove the email is safe" in response
    assert manager.active_flow is None
    assert manager.answers == {}


def test_non_phishing_message_uses_fallback():
    manager = DialogueManager()

    response = manager.handle_message(
        "Tell me about password security",
        lambda message: "Fallback response"
    )

    assert response == "Fallback response"
    assert manager.active_flow is None
