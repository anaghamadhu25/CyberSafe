
from phase2.chatbot.intent_recognition import recognize_intent
from phase2.engine.forward_chaining import forward_chain
from phase2.engine.rule_tracing import trace_inference
from phase2.knowledge_base.rules import RULES
from phase2.chatbot.dialogue_manager import DialogueManager
from phase2.chatbot.email_analyzer import analyze_email
from phase2.knowledge_base.faq import get_faq_response


GENERAL_RESPONSES = {
    "greeting": (
        "Hello! I am CYBERSAFE. Ask me about phishing, passwords, "
        "malware, scams or account security."
    ),
    "goodbye": "Goodbye! Stay safe online.",
    "phishing_definition": (
        "Phishing is a cyberattack in which attackers impersonate "
        "trusted sources to trick people into revealing sensitive "
        "information or clicking malicious links."
    ),
    "social_engineering": (
        "Social engineering is the manipulation of people into "
        "revealing confidential information or performing actions "
        "that compromise security."
    ),
    "out_of_scope": (
        "This question appears to be outside my cybersecurity "
        "knowledge base. I can help with phishing, password security, "
        "malware, ransomware, scams, account protection and online privacy."
    ),
    "unknown": (
        "I couldn't identify your question. Please rephrase it "
        "or ask about a cybersecurity topic."
    ),
    "why_explanation": (
        "Please specify the cybersecurity issue you want explained "
        "so I can show the relevant rule-based reasoning."
    )
}


def generate_response(user_input):

    intent = recognize_intent(user_input)

    # Reject explicitly out-of-scope questions first.
    if intent == "out_of_scope":
        return GENERAL_RESPONSES["out_of_scope"]

    # Retrieve a relevant predefined cybersecurity answer.
    faq_response = get_faq_response(user_input)

    if faq_response:
        return faq_response

    # Avoid treating an ordinary explanation request
    # as a cybersecurity question.
    if intent == "why_explanation":
        return GENERAL_RESPONSES["out_of_scope"]

    if intent in GENERAL_RESPONSES:
        return GENERAL_RESPONSES[intent]

    topic_responses = {
        "phishing_detection": (
            "Use 'analyze email' to inspect an email."
        ),

        "two_factor_authentication": (
            "MFA adds another layer of account protection. "
            "Tell me which account or authentication method "
            "you want to examine."
        ),

        "password_security": (
            "I can check password security indicators. "
            "Never share your actual password. "
            "You can provide its length and whether it is reused."
        ),

        "malware_definition": (
            "Malware is software designed to harm, disrupt or "
            "gain unauthorised access to systems. Describe the "
            "suspicious software or behaviour you want to examine."
        ),

        "ransomware": (
            "Ransomware is malware that can encrypt files or "
            "prevent access to systems. Describe what happened "
            "to your device."
        ),

        "url_safety": (
            "Provide the URL you want to examine."
        ),

        "scam_response": (
            "Describe the offer or message you received. "
            "Do not send money or gift cards before verifying it."
        ),

        "account_protection": (
            "Describe the account security issue, such as an "
            "unrecognised login or disabled MFA."
        ),

        "data_privacy": (
            "Describe the app or permissions you want to examine."
        ),

        "social_engineering": (
            "Social engineering involves manipulating people "
            "into revealing information or taking unsafe actions."
        )
    }

    if intent in topic_responses:
        return topic_responses[intent]

    return GENERAL_RESPONSES["unknown"]


def analyze_email_message():

    print("\nPaste the email text:")
    email_text = input("Email: ").strip()

    sender_email = input(
        "Enter the sender's email address: "
    ).strip()

    email_facts = analyze_email(email_text, sender_email)

    print("\nDetected indicators:")

    if not email_facts:
        return (
            "No configured phishing indicators were detected. "
            "This does not prove the email is safe."
        )

    for fact in email_facts:
        print("-", fact[0])

    _, inferred = forward_chain(email_facts, RULES)

    conclusion = ("potentially_phishing", "user_email")

    if conclusion not in inferred:
        return (
            "The phishing rule was not satisfied. "
            "This does not prove the email is safe."
        )

    traces = trace_inference(
        conclusion,
        email_facts,
        RULES
    )

    response = [
        "Potential phishing detected!",
        "Conclusion: " + str(conclusion)
    ]

    for trace in traces:
        response.append("Rule applied: " + trace["rule_id"])
        response.append(trace["explanation"])

    response.append(
        "Do not click suspicious links or share passwords. "
        "Verify the sender independently."
    )

    return "\n".join(response)


if __name__ == "__main__":

    manager = DialogueManager()

    print("CYBERSAFE Chatbot")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("CYBERSAFE: Goodbye!")
            break

        if user_input.lower() in (
            "analyze email",
            "check this email"
        ):
            response = analyze_email_message()

        else:
            response = manager.handle_message(
                user_input,
                generate_response
            )

        print("\nCYBERSAFE:")
        print(response)
        print()
