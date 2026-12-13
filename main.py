"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Entry for the make.fun one-line contest. Running this module writes the
entry sentence to /output/entry.txt when /output exists, otherwise to
./entry.txt, with no trailing newline.
"""

import os

SENTENCE = (
    "In my defense, 399 of those config lines are just me not trusting "
    "myself with the one that prints hello world."
)


def validate(sentence):
    """Check the entry stays a single, on-topic line."""
    if not sentence:
        raise ValueError("entry must not be empty")
    if "\n" in sentence or "\r" in sentence or "\t" in sentence:
        raise ValueError("entry must be a single line without tabs")
    for char in sentence:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if len(sentence) > 200:
        raise ValueError("entry must be at most 200 characters")
    if "399" not in sentence:
        raise ValueError('entry must mention "399"')
    if "hello world" not in sentence:
        raise ValueError('entry must mention "hello world"')
    return sentence


def main():
    sentence = validate(SENTENCE)
    output_dir = "/output" if os.path.isdir("/output") else "."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)
    print(sentence)


if __name__ == "__main__":
    main()
