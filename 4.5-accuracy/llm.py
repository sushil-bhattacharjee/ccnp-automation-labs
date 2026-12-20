# llm.py: one ask() for every LLM. All four speak the OpenAI API, so one client does it.
import json                                            # tool arguments arrive as JSON text
import os                                              # read environment variables
from openai import OpenAI                              # pip install openai

PROVIDERS = {  # LLM_PROVIDER: (API address, environment variable with the key, default model)
    "ollama":  (os.environ.get("OLLAMA_URL", "http://localhost:11434") + "/v1", None, "llama3.1:8b"),
    "openai":  ("https://api.openai.com/v1", "OPENAI_API_KEY", "gpt-4o-mini"),
    "claude":  ("https://api.anthropic.com/v1/", "ANTHROPIC_API_KEY",
                "claude-haiku-4-5-20251001"),
    "copilot": ("https://models.github.ai/inference", "GITHUB_TOKEN", "openai/gpt-4o-mini"),
}
PROVIDER = os.environ.get("LLM_PROVIDER", "ollama")    # which LLM to use
URL, KEY, MODEL = PROVIDERS[PROVIDER]
MODEL = os.environ.get("LLM_MODEL", MODEL)             # LLM_MODEL overrides the default
client = OpenAI(base_url=os.environ.get("LLM_URL", URL),            # LLM_URL overrides the address
                api_key=os.environ[KEY] if KEY else "ollama")       # Ollama needs no key


def ask(messages, tools=None, **options):
    """Send the conversation (and the tools); return the text, the tool calls, and the message to keep.
    options: extra settings such as temperature=0 (4.5)."""
    extra = {"tools": [{"type": "function", "function": t} for t in tools]} if tools else {}
    msg = client.chat.completions.create(model=MODEL, messages=messages, **extra, **options).choices[0].message
    calls = [{"id": c.id, "name": c.function.name, "args": json.loads(c.function.arguments or "{}")}
             for c in msg.tool_calls or []]
    keep = {"role": "assistant", "content": msg.content or ""}       # the reply, to send back next time
    if msg.tool_calls:                                 # with the tool calls, so the tool answers match up
        keep["tool_calls"] = [c.model_dump() for c in msg.tool_calls]
    return {"text": msg.content or "", "tool_calls": calls, "message": keep}
