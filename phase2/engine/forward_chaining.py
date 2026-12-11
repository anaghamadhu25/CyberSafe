from phase2.engine.unification import unify
from phase2.knowledge_base.facts import FACTS
from phase2.knowledge_base.rules import RULES

def apply_substitution(expression, substitution):
    """Replace variables in an expression using substitutions."""
    result = [expression[0]]

    for term in expression[1:]:
        while isinstance(term, str) and term.startswith("?") and term in substitution:
            term = substitution[term]
        result.append(term)

    return tuple(result)


def match_conditions(conditions, facts, substitution=None):
    """Find substitutions that satisfy all rule conditions."""
    if substitution is None:
        substitution = {}

    if not conditions:
        yield substitution
        return

    first_condition = apply_substitution(conditions[0], substitution)

    for fact in facts:
        new_substitution = unify(first_condition, fact, substitution)

        if new_substitution is not None:
            yield from match_conditions(
                conditions[1:],
                facts,
                new_substitution
            )


def forward_chain(facts=None, rules=None):
    """
    Apply rules repeatedly until no new facts can be inferred.
    Returns all original and inferred facts.
    """
    if facts is None:
        facts = FACTS

    if rules is None:
        rules = RULES

    known_facts = list(facts)
    added_facts = []

    changed = True

    while changed:
        changed = False

        for rule in rules:
            for substitution in match_conditions(rule.body, known_facts):
                conclusion = apply_substitution(rule.head, substitution)

                if conclusion not in known_facts:
                    known_facts.append(conclusion)
                    added_facts.append(conclusion)
                    changed = True

    return known_facts, added_facts


if __name__ == "__main__":
    all_facts, inferred_facts = forward_chain()

    print("Total facts:", len(all_facts))
    print("New facts inferred:", len(inferred_facts))

    print("\nInferred conclusions:")
    for fact in inferred_facts:
        print(fact)
