# Exercise 1: add two questions to the test set, then run it with temperature 0 and compare
from llm import ask, PROVIDER, MODEL

CASES = [
    ("Which TCP port does NETCONF over SSH use? Answer with the number only.", "830"),
    ("Which YANG data type holds an IPv4 address in ietf-inet-types? Name only.", "ipv4-address"),   # the expected text
    ("Which TCP port does RESTCONF use by default? Number only.", "443"),   # a question whose correct answer contains 443
]
RUNS = 3

passed = 0
for question, must in CASES:
    ok = sum(must.lower() in ask([{"role": "user", "content": question}], temperature=0)["text"].lower()   # the setting for "always the most likely"
             for _ in range(RUNS))
    print(f"{ok}/{RUNS}  {question[:60]}")
    passed += ok
print(f"accuracy: {100 * passed / (RUNS * len(CASES)):.0f}%")
