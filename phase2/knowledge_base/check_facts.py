from facts import FACTS

print("Total facts:", len(FACTS))
print("\nSample facts:")
for fact in FACTS[:5]:
    print(fact)

invalid_facts = [
    fact for fact in FACTS
    if not isinstance(fact, tuple) or len(fact) < 2
]

if invalid_facts:
    print("\nInvalid facts found:", invalid_facts)
else:
    print("\nAll facts have a valid basic structure.")
