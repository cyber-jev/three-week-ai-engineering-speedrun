#!/usr/bin/env python3
# word_count.py
# Your script should:
# 1. Read the file
# 2. Count total words
# 3. Count total lines
# 4. Find the 3 most common words
# 5. Print a clean summary

# STARTER CODE — fill in the blanks

import re

def read_file(filename):
    # TODO: open and return file content
    with open(filename, "r") as f:
        return f.read()

def count_words(text):
    return len(text.split())


def count_lines(text):
    return len(text.splitlines())
    

def top_words(text, n=3):
    # Normalize the text for case-insensitive counting.
    lower_text = text.lower()

    # Find word tokens using a regular expression.
    # This keeps words like "don't" and ignores punctuation.
    words = re.findall(r"\b[a-zA-Z']+\b", lower_text)
    print(f"DEBUG: Found words: {words}")

    # Count each word in a dictionary.
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    # Sort by frequency descending, then alphabetically ascending.
    sorted_words = sorted(counts.items(), key=lambda item: (-item[1], item[0]))

    # Return only the top n results.
    return sorted_words[:n]


def top_words_simple(text, n=3):
    # A more beginner-friendly version without regular expressions.
    # Convert text to lowercase first.
    lower_text = text.lower()

    # Remove common punctuation characters so words split cleanly.
    for char in ".,!?:;\"()[]{}":
        lower_text = lower_text.replace(char, "")

    # Split on whitespace to get individual words.
    words = lower_text.split()

    # Count words in a dictionary.
    counts = {}
    for word in words:
        if word:
            counts[word] = counts.get(word, 0) + 1

    # Build a list of the most common words one by one.
    most_common = []
    while counts and len(most_common) < n:
        top_word = max(counts, key=counts.get)
        most_common.append((top_word, counts[top_word]))
        del counts[top_word]

    return most_common


def main():
    content = read_file("notes.txt")
    print(f"Total words: {count_words(content)}")
    print(f"Total lines: {count_lines(content)}")
    print(f"Top 3 words (regex): {top_words(content)}")
    print(f"Top 3 words (simple): {top_words_simple(content)}")

main()