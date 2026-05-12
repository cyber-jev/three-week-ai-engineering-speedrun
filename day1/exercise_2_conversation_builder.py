#!/usr/bin/env python3

# Build a function that simulates building a conversation history
# and saves it to a JSON file

def build_conversation(system_prompt, exchanges):
    """
    system_prompt: string
    exchanges: list of tuples like [("user msg", "ai msg"), ...]
    returns: list of message dicts
    """

    conversation = []

    # Add the system prompt first.
    conversation.append({"role": "system", "content": system_prompt})

    # Add each pair of user and assistant messages.
    for user_msg, ai_msg in exchanges:
        conversation.append({"role": "user", "content": user_msg})
        conversation.append({"role": "assistant", "content": ai_msg})

    return conversation

# Test it with this:
exchanges = [
    ("What is Python?", "Python is a programming language."),
    ("Is it good for AI?", "Yes, it is the most popular language for AI.")
]

result = build_conversation("You are a helpful tutor.", exchanges)

# Save to JSON and print it nicely
import json

with open("conversation.json", "w") as f:
    json.dump(result, f, indent=2)

print(json.dumps(result, indent=2))