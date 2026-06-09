import os
from anthropic import Anthropic
from openai import OpenAI


def _anthropic(prompt: str, model: str, max_tokens: int) -> str:
    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text.strip()


def _openai(prompt: str, model: str, max_tokens: int) -> str:
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content.strip()


REGISTRY = {
    "claude-haiku-4-5-20251001": _anthropic,
    "claude-sonnet-4-6":         _anthropic,
    "claude-opus-4-8":           _anthropic,
    "gpt-4o-mini":               _openai,
    "gpt-4o":                    _openai,
}


def call(model: str, prompt: str, max_tokens: int = 512) -> str:
    if model not in REGISTRY:
        raise ValueError(f"Unknown model: {model}. Available: {list(REGISTRY)}")
    return REGISTRY[model](prompt, model, max_tokens)
