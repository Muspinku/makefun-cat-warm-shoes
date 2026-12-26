"""Warm Shoes, Eye Contact — one-line excuse entry.

The entry is assembled from its narrative beats so each beat can be
reviewed on its own: the readiness, the cat's occupation of the warm
shoes, the held eye contact, the rejected appeal, and the verdict on
the meeting. Joined in order they reproduce the submitted line exactly.
"""

# Beat 1: the speaker was, in fact, ready on time.
OPENING = "I was ready on time,"

# Beat 2: the obstruction — a cat settled on warm shoes.
OBSTRUCTION = "but my cat sat on my warm shoes,"

# Beat 3: the standoff — unbroken eye contact.
STANDOFF = "held eye contact,"

# Beat 4: due process was attempted and denied.
APPEAL = "and rejected every appeal;"

# Beat 5: the ruling that followed from the cat's decision.
VERDICT = "the meeting was apparently optional."

# The beats in story order; a single space joins neighbouring beats.
BEATS = (OPENING, OBSTRUCTION, STANDOFF, APPEAL, VERDICT)


def build_entry():
    """Join the narrative beats into the final one-line entry."""
    return " ".join(BEATS)


# Competition limits for the entry line, in characters.
MIN_LENGTH = 1
MAX_LENGTH = 159

# Where the grader expects the finished entry.
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(entry):
    """Check the entry is a single line within the length limits."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            "entry length %d outside %d-%d" % (len(entry), MIN_LENGTH, MAX_LENGTH)
        )
    return entry


def main():
    """Build, validate, and write the entry for the grader."""
    import os

    entry = validate_entry(build_entry())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(len(entry))


if __name__ == "__main__":
    main()
