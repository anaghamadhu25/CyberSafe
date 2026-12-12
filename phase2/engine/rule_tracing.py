
from phase2.engine.forward_chaining import (
    apply_substitution,
    match_conditions
)
from phase2.knowledge_base.facts import FACTS
from phase2.knowledge_base.rules import RULES


def trace_inference(fact, facts=None, rules=None):
    """Explain which rule supports an inferred fact."""

    if facts is None:
        facts = FACTS

    if rules is None:
        rules = RULES

    traces = []

    for rule in rules:
        substitution = {}

        from phase2.engine.unification import unify

        substitution = unify(rule.head, fact)

        if substitution is None:
            continue

        for matched in match_conditions(
            rule.body, facts, substitution
        ):
            conditions = [
                apply_substitution(condition, matched)
                for condition in rule.body
            ]

            traces.append({
                "rule_id": rule.rule_id,
                "conditions": conditions,
                "conclusion": fact,
                "explanation": rule.explanation
            })

    return traces


if __name__ == "__main__":
    test_fact = ("potentially_phishing", "email_01")

    results = trace_inference(test_fact)

    for result in results:
        print("\nRule:", result["rule_id"])
        print("Matched conditions:")
        for condition in result["conditions"]:
            print(" -", condition)

        print("Conclusion:", result["conclusion"])
        print("Explanation:", result["explanation"])
