from phase2.chatbot.intent_recognition import recognize_intent
from phase2.engine.knowledge_retrieval import retrieve_knowledge


def process_user_input(user_input):
    """
    Process user input by recognizing intent
    and retrieving relevant cybersecurity knowledge.
    """

    intent = recognize_intent(user_input)

    knowledge = retrieve_knowledge(intent)

    return {
        "user_input": user_input,
        "intent": intent,
        "knowledge": knowledge
    }


if __name__ == "__main__":
    print("CyberSafe AI - Chatbot Engine Test")

    test_input = "What is phishing?"

    result = process_user_input(test_input)

    print("\nUser Input:", result["user_input"])
    print("Detected Intent:", result["intent"])

    if result["knowledge"]:
        print("\nRetrieved Knowledge:")

        for key, value in result["knowledge"].items():
            print(f"\n{key.replace('_', ' ').title()}:")

            if isinstance(value, list):
                for item in value:
                    print("-", item)
            else:
                print(value)

    else:
        print("\nNo relevant cybersecurity knowledge found.")