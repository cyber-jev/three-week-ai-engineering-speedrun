#!/usr/bin/env python3

import json

# Given this messy data, write a script that:
# 1. Filters out messages with empty content
# 2. Converts all content to lowercase
# 3. Counts total characters across all user messages only
# 4. Saves cleaned messages to clean_messages.json

raw_messages = [
    {"role": "user", "content": "What is Machine Learning?"},
    {"role": "assistant", "content": "ML is a subset of AI."},
    {"role": "user", "content": ""},
    {"role": "user", "content": "Give me an EXAMPLE please."},
    {"role": "assistant", "content": ""},
    {"role": "system", "content": "You are helpful."}
]

# Step 1: Filter out messages with empty content
cleaned_messages = [msg for msg in raw_messages if msg["content"].strip()]

# Step 2: Convert all content to lowercase
for msg in cleaned_messages:
    msg["content"] = msg["content"].lower()

# Step 3: Count total characters across all user messages only
user_messages = [msg for msg in cleaned_messages if msg["role"] == "user"]
total_chars = sum(len(msg["content"]) for msg in user_messages)

# Step 4: Save cleaned messages to clean_messages.json
with open("clean_messages.json", "w") as f:
    json.dump(cleaned_messages, f, indent=4)

print(f"Total characters in user messages: {total_chars}")
print("Cleaned messages saved to clean_messages.json")