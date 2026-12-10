from facts import FACTS
from rules import RULES

def get_predicate(fact):
    return fact[0]

def get_arity(fact):
    return len(fact) - 1

def get_variables(expression):
    """Find variables beginning with ?."""
    return {
        value for value in expression[1:]
        if isinstance(value, str) and value.startswith("?")
    }

def check_fact_consistency():
    """Check whether facts use consistent argument counts."""

    arities = {}
    for fact in FACTS:
        predicate = get_predicate(fact)
        arity = get_arity(fact)
        if predicate in arities and arities[predicate] != arity:
            print(
                f"ERROR: Predicate '{predicate}' has inconsistent "
                f"argument counts."
            )
            return False
        arities[predicate] = arity
    print("PASS: Fact predicate argument counts are consistent.")
    return True

def check_rule_consistency():
    """Check the structure and consistency of registered rules."""

    if not RULES:
        print("WARNING: No domain rules have been added yet.")
        return False
    fact_arities = {}
    for fact in FACTS:
        fact_arities[fact[0]] = len(fact) - 1
    rule_ids = set()
    all_valid = True
    for rule in RULES:
        print(f"\nChecking {rule.rule_id}...")
        if rule.rule_id in rule_ids:
            print("ERROR: Duplicate rule ID.")
            all_valid = False
        rule_ids.add(rule.rule_id)
        if not isinstance(rule.head, tuple) or len(rule.head) < 2:
            print("ERROR: Invalid rule conclusion.")
            all_valid = False
            continue
        if not isinstance(rule.body, list) or not rule.body:
            print("ERROR: Rule conditions must be a non-empty list.")
            all_valid = False
            continue
        bound_variables = set()
        rule_valid = True
        for condition in rule.body:
            if not isinstance(condition, tuple) or len(condition) < 2:
                print("ERROR: Invalid condition format:", condition)
                rule_valid = False
                continue
            predicate = condition[0]
            arity = len(condition) - 1
            if predicate not in fact_arities:
                print(
                    f"ERROR: Condition predicate '{predicate}' "
                    "does not appear in the facts."
                )
                rule_valid = False
                continue
            if fact_arities[predicate] != arity:
                print(
                    f"ERROR: Argument count mismatch for '{predicate}'."
                )
                rule_valid = False
            bound_variables.update(get_variables(condition))
        head_variables = get_variables(rule.head)
        unbound = head_variables - bound_variables
        if unbound:
            print("ERROR: Unbound conclusion variables:", unbound)
            rule_valid = False
        if rule_valid:
            print("PASS: Rule structure and variable checks passed.")
        else:
            all_valid = False
    return all_valid

if __name__ == "__main__":
    print("CYBERSAFE RULE CONSISTENCY CHECK")
    print("--------------------------------")
    facts_ok = check_fact_consistency()
    rules_ok = check_rule_consistency()
    print("\n--------------------------------")
    if facts_ok and rules_ok:
        print("All registered rule checks passed.")
    else:
        print("Some checks are pending or need correction.")

