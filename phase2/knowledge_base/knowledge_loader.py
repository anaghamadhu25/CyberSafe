import json
from pathlib import Path


def load_knowledge_base():
    """
    Load cybersecurity knowledge from the JSON file.
    """

    file_path = Path(__file__).parent / "knowledge_base.json"

    with open(file_path, "r", encoding="utf-8") as file:
        knowledge_base = json.load(file)

    return knowledge_base


if __name__ == "__main__":
    knowledge = load_knowledge_base()

    print("Knowledge Base Loaded Successfully!")
    print("Available Topics:")

    for topic in knowledge:
        print("-", topic)

    print("\nPhishing Information:")

    phishing_info = knowledge.get("phishing")

    print("Definition:", phishing_info["definition"])
    print("Prevention:")

    for point in phishing_info["prevention"]:
        print("-", point)