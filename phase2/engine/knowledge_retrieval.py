from phase2.knowledge_base.knowledge_loader import load_knowledge_base


def retrieve_knowledge(intent):
    """
    Retrieve cybersecurity information based on the detected intent.
    """

    knowledge_base = load_knowledge_base()

    if intent in knowledge_base:
        return knowledge_base[intent]

    return None


if __name__ == "__main__":
    print("CyberSafe AI - Knowledge Retrieval Test")

    test_intent = "phishing"

    result = retrieve_knowledge(test_intent)

    if result:
        print("\nKnowledge Retrieved Successfully!")
        print("Topic:", test_intent)

        for key, value in result.items():
            print(f"\n{key.replace('_', ' ').title()}:")

            if isinstance(value, list):
                for item in value:
                    print("-", item)
            else:
                print(value)

    else:
        print("No knowledge found for this intent.")