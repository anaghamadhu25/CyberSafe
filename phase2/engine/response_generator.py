def generate_response(intent, knowledge):
    """
    Generate a readable chatbot response using the detected intent
    and retrieved cybersecurity knowledge.
    """

    if intent == "greeting":
        return "Hello! I'm CyberSafe AI. I can help you learn about cybersecurity."

    if intent == "goodbye":
        return "Goodbye! Stay safe online."

    if intent == "out_of_scope":
        return "I'm designed to help with cybersecurity-related questions."

    if intent == "unknown":
        return "I'm sorry, I couldn't understand your question. Could you rephrase it?"

    if knowledge is None:
        return "I couldn't find relevant cybersecurity information for your question."

    response = ""

    definition = knowledge.get("definition")

    if definition:
        response += definition + "\n"

    for key, value in knowledge.items():

        if key == "definition":
            continue

        if isinstance(value, list):
            response += "\n" + key.replace("_", " ").title() + ":\n"

            for item in value:
                response += "- " + item + "\n"

        else:
            response += "\n" + key.replace("_", " ").title() + ":\n"
            response += str(value) + "\n"

    return response.strip()

if __name__ == "__main__":
    print("CyberSafe AI - Response Generator Test")

    sample_knowledge = {
        "definition": "Phishing is a cyberattack that tricks users into revealing sensitive information.",
        "prevention": [
            "Verify links before clicking.",
            "Avoid suspicious emails.",
            "Never share passwords."
        ]
    }

    response = generate_response(
        "phishing_definition",
        sample_knowledge
    )

    print("\nGenerated Response:\n")
    print(response)