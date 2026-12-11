
def is_variable(term):
    """Return True if the term is a variable such as ?email."""
    return isinstance(term, str) and term.startswith("?")


def unify(pattern, fact, substitution=None):
    """
    Match a rule condition with a fact.
    Return substitutions if they match, otherwise None.
    """

    if substitution is None:
        substitution = {}

    # Check that both inputs are tuples
    if not isinstance(pattern, tuple) or not isinstance(fact, tuple):
        return None

    # Check that neither tuple is empty
    if len(pattern) == 0 or len(fact) == 0:
        return None

    # Check that both predicates have the same name
    if pattern[0] != fact[0]:
        return None

    # Check that both predicates have the same number of elements
    if len(pattern) != len(fact):
        return None

    # Work on a copy of existing substitutions
    new_substitution = dict(substitution)

    # Match each argument
    for pattern_term, fact_term in zip(pattern[1:], fact[1:]):

        if is_variable(pattern_term):

            if pattern_term in new_substitution:
                if new_substitution[pattern_term] != fact_term:
                    return None
            else:
                new_substitution[pattern_term] = fact_term

        else:
            if pattern_term != fact_term:
                return None

    return new_substitution


if __name__ == "__main__":

    tests = [
        # Test 1: Successful variable matching
        (("unknown_sender", "?email"),
         ("unknown_sender", "email_01"),
         None,
         {"?email": "email_01"}),

        # Test 2: Existing substitution mismatch
        (("contains_suspicious_link", "?email"),
         ("contains_suspicious_link", "email_02"),
         {"?email": "email_01"},
         None),

        # Test 3: Numeric constant matching
        (("password_length_less_than", "?password", 15),
         ("password_length_less_than", "pw_02", 15),
         None,
         {"?password": "pw_02"}),

        # Test 4: Numeric constant mismatch
        (("password_length_less_than", "?password", 15),
         ("password_length_less_than", "pw_02", 12),
         None,
         None),

        # Test 5: Predicate name mismatch
        (("unknown_sender", "?email"),
         ("requests_password", "email_01"),
         None,
         None),

        # Test 6: Empty tuples
        ((), (), None, None),

        # Test 7: Different argument counts
        (("unknown_sender", "?email"),
         ("unknown_sender", "email_01", "extra"),
         None,
         None),
    ]

    passed = 0

    for i, (pattern, fact, subst, expected) in enumerate(tests, start=1):
        result = unify(pattern, fact, subst)

        status = "PASS" if result == expected else "FAIL"

        if status == "PASS":
            passed += 1

        print(f"Test {i}: {status} -> {result}")

    print("-" * 35)
    print(f"Results: {passed}/{len(tests)} tests passed")
