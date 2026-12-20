# verify.py: never trust an AI answer about the network: check it against parsed data (the ground truth)
import json                                            # read the parsed output
from llm import ask                                    # 4.4: one ask() for every LLM

OUTPUT = open("show_ip_ospf_neighbor.txt").read()      # the raw CLI output the AI reads
TRUTH = json.load(open("show_ip_ospf_neighbor.json"))  # the same output parsed by pyATS (3.4): structured, exact

question = "Is neighbor 10.71.72.72 FULL? Answer yes or no first, then one sentence."
reply = ask([{"role": "system", "content": "You are a network engineer. Use only the output given."},
             {"role": "user", "content": f"show ip ospf neighbor:\n{OUTPUT}\n{question}"}],
            temperature=0)                             # 0 = the most likely answer every time
ai_says_full = reply["text"].strip().lower().startswith("yes")   # what the AI claims

state = TRUTH["interfaces"]["GigabitEthernet4"]["neighbors"]["10.71.72.72"]["state"]   # what is true
really_full = state.startswith("FULL")

print("AI   :", reply["text"])
print("truth:", state)
print("MATCH" if ai_says_full == really_full else "WRONG: do not act on this answer")
