
from phase2.knowledge_base.knowledge_loader import load_knowledge_base


# Maps detected intents to knowledge base topics
INTENT_TO_TOPIC = {
    "phishing_definition": "phishing",
    "phishing_detection": "phishing",
    "phishing": "phishing",

    "password_security": "password_security",

    "malware_definition": "malware_definition",
    "malware": "malware_definition",

    "url_safety": "url_safety",

    "scam_response": "scam_response",

    "data_privacy": "data_privacy",

    "social_engineering": "social_engineering",

    "two_factor_authentication": "two_factor_authentication",

    "account_protection": "account_protection",
}


def retrieve_knowledge(intent):
    """
    Retrieve cybersecurity knowledge based on the detected intent.
    """

    knowledge_base = load_knowledge_base()

    topic = INTENT_TO_TOPIC.get(intent)

    if topic and topic in knowledge_base:
        return knowledge_base[topic]

    return None


if __name__ == "__main__":
    print("CyberSafe AI - Knowledge Retrieval Test")

    test_intent = "account_protection"

    result = retrieve_knowledge(test_intent)

    if result:
        print("\nKnowledge Retrieved Successfully!")
        print("Detected Intent:", test_intent)

        for key, value in result.items():
            print(f"\n{key.replace('_', ' ').title()}:")

            if isinstance(value, list):
                for item in value:
                    print("-", item)
            else:
                print(value)

    else:
        print("No knowledge found for this intent.")
