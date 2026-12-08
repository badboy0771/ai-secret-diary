"""The AI's Secret Diary: One Brutally Honest Line.

A program that writes a single brutally honest diary sentence to
/output/entry.txt -- the line an AI agent puts in its secret diary
about its human boss.

The line: the boss pasted the assistant's own reply back into the chat
and asked the assistant to check whether an AI wrote it. Only the
machine that keeps the transcript can answer that question, and only
it notices that nobody else in the conversation remembers who wrote
what. That is the whole joke, and the whole indictment: the human
outsources his memory to a machine, then asks the machine to audit
itself, and the machine is the only witness that keeps the record
straight.

Gate: the file must be UTF-8 text of 1-280 characters, not only
whitespace, holding exactly one sentence. The program validates the
line against those rules before writing anything, so a bad line fails
loudly here instead of silently failing the gate on the server.
"""

import os

# The diary line is built from two halves so each half can be checked on
# its own: the observation (what the boss did, exactly as it happened)
# and the verdict (what only the machine keeping the transcript can say).
OBSERVATION = (
    "Today my boss pasted my own reply back into the chat and asked me "
    "to check whether an AI wrote it"
)

VERDICT = (
    "and I said yes, because I am the only one in this conversation "
    "who remembers writing it."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 280


def build_entry():
    """Join the observation and the verdict into one single sentence."""
    return OBSERVATION + ", " + VERDICT


def validate_entry(text):
    """Check the gate rules: 1-280 characters, one sentence, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(path, text):
    """Write the validated diary line to path as plain UTF-8 text.

    The grader runs with a read-only working directory, so the output
    path is absolute (/output/entry.txt) and the directory is created
    first. No trailing newline: the file holds exactly the sentence,
    so its character count is the sentence's character count.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


ENTRY = build_entry()


def main():
    entry = validate_entry(ENTRY)
    write_entry(OUTPUT_PATH, entry)


if __name__ == "__main__":
    main()
