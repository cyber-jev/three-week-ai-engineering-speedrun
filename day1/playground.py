#!/usr/bin/env python3

messages = ["hello", "How are you?", "Goodbye"]

message = {
    "role": "user",
    "content": messages[0]
}

# print(type(message))
# print(message["role"])
# print(message["content"])


#1. Almost everything in AI engineering is a dict or a list of dicts.
conversation = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is Python?"},
    {"role": "assistant", "content": "Python is a programming language."},
    {"role": "user", "content": "Give me an example."}

]

# print(len(conversation))


#2. LOOPs
# for message in conversation:
#     if message["role"] == "user":
#         print("User said: " + message["content"])

# LOOP WITH INDEX
# for i, message in enumerate(conversation):
#     print(f"Message {i} : {message}")


# Conditionals
# role = "assistant"

# if role == "user":
#     print("This is from the user")
# elif role == "assistant":
#     print("This is from the AI")
# else:
#     print("This is a system message")

# Inline conditional (ternary)
# label = "AI" if role == "assistant" else "Human"
# print(label)  # AI


#3. FUNCTIONS
def build_message(content, role="user"):
    return {"role": role, "content": content}
# print(build_message("what is RAG"))
# print(build_message("You are very helpful assistant.", role="system"))

# multiple return values
def count_words_and_chars(text):
    words = len(text.split())
    chars = len(text)
    return words, chars

w, c = count_words_and_chars("Hello world this is python")
# print(f"Words: {w}, characters: {c}")

# List Comprehensions
# A python superpower, these are used to process chunks of text, filter messages, e.t.c
# Basic syntax: [expression for item in list]

# Regular loop version
words = ["hellp", "world", "python", "ai"]
upper_words = []
for word in words:
    upper_words.append(word.upper())

# List comprehension version (same result, one line)
upper_words = [word.upper() for word in words]
# print(upper_words)

# with conditions
long_words = [word for word in words if len(word) > 4]
# print(long_words)

# Real AI use case: extract just the content from messages get only user messages
user_messages = [msg["content"] for msg in conversation if msg["role"] == "user"]
# print(user_messages)


# 5. FIle I/O - READING & WRITING
#---writing a text file--
with open("notes.txt", "w") as f:
    f.write("AI Engineering notes\n")
    f.write("Day 1: python basics\n")

#--Reading a text file--
with open("notes.txt", "r") as f:
    content = f.read()
# print(content)

# --Reading line by line
# with open("notes.txt", "r") as f:
    # for line in f:
    #     print(line.strip()) # .strip() removes \n
    
# --JSON - critical for AI work---
import json

with open("conversation.json", "w") as f:
    json.dump(conversation, f, indent=2)

#loading it back
with open("conversation.json", "r") as f:
    loaded = json.load(f)

# print(loaded[0]["content"])


# 6. VIRTUAL ENVIROMENTS & PIP
# run these in terminal anytime you are starting a project in a virtual enviroment, 
# Create a virtual enviroment
# python -m venv ai_env

# Activate it
# on Windows:: ai_env\Scripts\activate
# On Mac/Linux:: source ai_env/bin/activate

# Install packages
# pip install openai langchain gardio

# Save your dependencies
# pip freeze > requirements.txt

# Install from requirements (on a new machine)
# pip install -r requirements.txt
# ?Why this matter:: Every project you deploy will need a requirements.txt so ge in the habit now.


# 7.F-STRINGS & STRING METHODS
model = "gtp-40"
tokens = 1500
cost = tokens * 0.000002

#f-string formatting
# print(f"Using model {model} with {tokens} tokens will cost ${cost:.4f}")

# text = "  Hello, World!  "
# print(text.strip())        # "Hello, World!"
# print(text.lower())        # "  hello, world!  "
# print(text.split(","))     # ['  Hello', ' World!  ']
# print("AI" in "AI Engineer") # True
# print(text.strip().upper().split(",")) 