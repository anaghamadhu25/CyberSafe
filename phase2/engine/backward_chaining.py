from itertools import count

from phase2.engine.unification import unify
from phase2.knowledge_base.facts import FACTS
from phase2.knowledge_base.rules import RULES

MAX_DEPTH = 10
_rename_counter = count(1)


def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


def apply_substitution(expression, substitution):
    """Replace bound variables in a tuple with their values."""
    result = [expression[0]]
    for term in expression[1:]:
        while is_variable(term) and term in substitution:
            term = substitution[term]
        result.append(term)
    return tuple(result)


def rename_rule(rule):
    """Give a rule fresh variable names so separate uses never clash."""
    suffix = f"_{next(_rename_counter)}"

    def rename(expression):
        return (expression[0],) + tuple(
            term + suffix if is_variable(term) else term
            for term in expression[1:]
        )

    return rename(rule.head), [rename(condition) for condition in rule.body]


def goal_bindings(goal, substitution):
    """Keep only the goal's own variables, fully resolved."""
    bindings = {}
    for term in goal[1:]:
        if is_variable(term):
            value = term
            while is_variable(value) and value in substitution:
                value = substitution[value]
            if not is_variable(value):
                bindings[term] = value
    return bindings


def prove(goal, facts, rules, depth=0):
    """Generate every substitution that proves the goal."""
    if depth > MAX_DEPTH:
        return

    # Step 1: the goal matches a known fact
    for fact in facts:
        substitution = unify(goal, fact)
        if substitution is not None:
            yield substitution

    # Step 2: the goal matches a rule conclusion, so prove the rule's conditions
    for rule in rules:
        head, body = rename_rule(rule)
        head_substitution = unify(head, goal)
        if head_substitution is None:
            continue
        for substitution in prove_all(body, head_substitution, facts, rules, depth + 1):
            yield goal_bindings(goal, substitution)


def prove_all(conditions, substitution, facts, rules, depth):
    """Prove every condition using the same variable bindings (AND)."""
    if not conditions:
        yield substitution
        return

    first = apply_substitution(conditions[0], substitution)
    for new_bindings in prove(first, facts, rules, depth):
        merged = {**substitution, **new_bindings}
        yield from prove_all(conditions[1:], merged, facts, rules, depth)


def backward_chain(goal, facts=None, rules=None):
    """
    Attempt to prove a goal using facts and rules.
    Returns a substitution dict (possibly {}) if proved, otherwise None.
    """

    if facts is None:
        facts = FACTS

    if rules is None:
        rules = RULES

    return next(prove(goal, facts, rules), None)