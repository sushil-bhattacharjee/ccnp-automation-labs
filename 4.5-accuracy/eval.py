# eval.py: measure accuracy. Ask each question several times; count the answers that contain what they must.
from llm import ask, PROVIDER, MODEL                   # 4.4: one ask() for every LLM

CASES = [  # question, and the text a correct answer must contain (a small "golden" test set)
    ("Which TCP port does NETCONF over SSH use? Answer with the number only.", "830"),
    ("Which HTTP method changes part of a RESTCONF resource without replacing it? One word.", "PATCH"),
    ("Give the Cisco IOS XE command that lists OSPF neighbors. Command only.", "show ip ospf neighbor"),
    ("What is the default administrative distance of OSPF on Cisco IOS? Number only.", "110"),
]
RUNS = 3                                               # the same question gives different answers: ask more than once

total = passed = 0
print(f"model: {PROVIDER} / {MODEL}")
for question, must in CASES:
    ok = 0
    for _ in range(RUNS):
        answer = ask([{"role": "user", "content": question}])["text"]
        ok += must.lower() in answer.lower()           # True counts as 1
    print(f"{ok}/{RUNS}  {question[:60]}")
    total += RUNS
    passed += ok
print(f"accuracy: {passed}/{total} = {100 * passed / total:.0f}%")
