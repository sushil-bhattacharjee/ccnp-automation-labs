# Exercise 1: add two questions to the test set, then run it with temperature 0 and compare
from llm import ask, PROVIDER, MODEL

CASES = [
    ("Which TCP port does NETCONF over SSH use? Answer with the number only.", "830"),
    ("Which YANG data type holds an IPv4 address in ietf-inet-types? Name only.", "____"),   # TODO: the expected text
    ("____", "443"),                                   # TODO: a question whose correct answer contains 443
]
RUNS = 3

passed = 0
for question, must in CASES:
    ok = sum(must.lower() in ask([{"role": "user", "content": question}], ____=0)["text"].lower()   # TODO: the setting for "always the most likely"
             for _ in range(RUNS))
    print(f"{ok}/{RUNS}  {question[:60]}")
    passed += ok
print(f"accuracy: {100 * passed / (RUNS * len(CASES)):.0f}%")
