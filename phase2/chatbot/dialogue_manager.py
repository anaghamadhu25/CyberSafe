
from phase2.chatbot.intent_recognition import recognize_intent
from phase2.engine.forward_chaining import forward_chain
from phase2.engine.rule_tracing import trace_inference
from phase2.knowledge_base.rules import RULES


class DialogueManager:
    def __init__(self):
        self.active_flow = None
        self.answers = {}
        self.questions = [
            (
                "unknown_sender",
                "Is the sender unknown or unfamiliar? (yes/no)"
            ),
            (
                "contains_suspicious_link",
                "Does the email contain a suspicious link? (yes/no)"
            ),
            (
                "requests_password",
                "Does it ask you to provide your password? (yes/no)"
            )
        ]

    def start_phishing_flow(self):
        self.active_flow = "phishing"
        self.answers = {}
        return (
            "I can help check for phishing indicators.\n"
            + self.questions[0][1]
        )

    def process_answer(self, answer):
        answer = answer.strip().lower()

        if answer not in ("yes", "no"):
            return "Please answer yes or no."

        predicate, question = self.questions[len(self.answers)]

        self.answers[predicate] = answer

        if len(self.answers) < len(self.questions):
            return self.questions[len(self.answers)][1]

        return self.finish_phishing_flow()

    def finish_phishing_flow(self):
        email_facts = []

        for predicate, answer in self.answers.items():
            if answer == "yes":
                email_facts.append((predicate, "user_email"))

        all_facts, inferred_facts = forward_chain(
            email_facts,
            RULES
        )

        conclusion = (
            "potentially_phishing",
            "user_email"
        )

        self.active_flow = None
        self.answers = {}

        if conclusion not in inferred_facts:
            return (
                "CYBERSAFE: The phishing rule was not satisfied. "
                "All three indicators are required for this rule. "
                "This does not prove the email is safe."
            )

        traces = trace_inference(
            conclusion,
            email_facts,
            RULES
        )

        response = [
            "CYBERSAFE: Multiple phishing indicators were identified.",
            f"Conclusion: {conclusion}",
        ]

        for trace in traces:
            response.append(f"Rule applied: {trace['rule_id']}")
            response.append(trace["explanation"])

        response.append(
            "Do not click suspicious links or share passwords. "
            "Verify the sender through an official channel."
        )

        return "\n".join(response)

    def handle_message(self, user_input, fallback_handler):
        if self.active_flow == "phishing":
            return self.process_answer(user_input)

        intent = recognize_intent(user_input)

        if intent == "phishing_detection":
            return self.start_phishing_flow()

        return fallback_handler(user_input)
