# chatbot.py: a chat about network automation. No tools: the LLM only answers from what it knows.
from llm import ask, PROVIDER, MODEL                   # our one function for every LLM

history = [{"role": "system",                          # the system prompt: who the bot is, how to answer
            "content": "You are a network automation tutor for CCNP AUTOCOR (350-901). "
                       "Answer in short, simple steps. Use Cisco IOS XE examples."}]

print(f"chatbot ({PROVIDER} / {MODEL}). Type 'quit' to stop.")
while True:
    question = input("you> ").strip()                  # read one question
    if question.lower() in ("quit", "exit"):
        break
    history.append({"role": "user", "content": question})     # add it to the conversation
    reply = ask(history)                               # send the WHOLE conversation: the LLM has no memory
    history.append(reply["message"])                   # keep the answer for the next question
    print("bot>", reply["text"])
