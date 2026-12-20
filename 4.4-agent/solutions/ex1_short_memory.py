# Exercise 1: context engineering. A long chat fills the context window (cost, speed, limits).
# Send the system prompt, the last 6 messages and the new question; forget the rest.
from llm import ask, PROVIDER, MODEL

SYSTEM = {"role": "system", "content": "You are a network automation tutor. Answer in short, simple steps."}
history = []                                           # user and assistant messages only
KEEP = 6                                               # how many recent messages to keep

print(f"chatbot ({PROVIDER} / {MODEL}). Type 'quit' to stop.")
while True:
    question = input("you> ").strip()
    if question.lower() in ("quit", "exit"):
        break
    history.append({"role": "user", "content": question})
    reply = ask([SYSTEM] + history)                    # what goes after the system prompt
    history.append(reply["message"])
    history = history[-KEEP:]                              # keep only the last KEEP messages
    print(f"bot> {reply['text']}   [{len(history)} messages kept]")
