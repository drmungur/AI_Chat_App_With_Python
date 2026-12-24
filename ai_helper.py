"""OpenAI chat-completion helper for AI Helper."""

import os

from openai import OpenAI

import env_set_up


def send_message(message):
    """Send a user message to the configured OpenAI chat model.

    The API key is read from the environment (prompting once if missing).
    The model can be overridden with AI_HELPER_MODEL.
    """
    prompt = message.strip()
    if not prompt:
        raise ValueError("Message cannot be empty.")

    client = OpenAI(api_key=env_set_up.get_api_key())
    completion = client.chat.completions.create(
        model=os.getenv("AI_HELPER_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
    )

    answer = completion.choices[0].message.content
    return (answer or "").strip()
