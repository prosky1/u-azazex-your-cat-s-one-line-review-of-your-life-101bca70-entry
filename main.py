"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review to /output/entry.txt.
The line is built from three escalating beats (career, money,
relationship) and a short final verdict, in the cat's own voice.
"""

import os

BEATS = (
    "He got the promotion",
    "a $2,000 sofa",
    "and a girlfriend who took my side of the bed",
)
PAYOFF = "I got the delivery box."
VERDICT = "Five stars. For the box."


def review():
    return f"{', '.join(BEATS)}; {PAYOFF} {VERDICT}"


def validate(line):
    """Enforce the gate: one line of 1-199 characters, not only space."""
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review is {len(line)} characters, gate is 1-199")
    if not line.strip():
        raise ValueError("review must not be only white space")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main():
    line = validate(review())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
