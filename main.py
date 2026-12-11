#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

A make.fun bounty entry. Running this program produces the review:
one line, no more than 199 characters, written to entry.txt inside
the output directory the grader provides.

How the line was chosen
-----------------------
Five candidate reviews were drafted, each built around a different
household scene, then scored against the judge's published brief:
dog's point of view first, a fresh laugh rather than a stock kibble
or walk joke, the dog's voice held end to end, one exact household
detail, and the Yelp shape (a star rating up front) without letting
the format crowd out the joke. The brief also warns that a review
landing its joke early beats one saving it for a final clause.

The also-rans: slow service at the back-door bell with a saved warm
spot on the couch; a Sunday meatball dropped "by accident"; the
neighbour's cat Biscuit greeted by name while the guard dog gets
told to move away from the fridge; and fourteen formal complaints
about the vacuum, the predator she feeds electricity to.

The winner keeps the animal logic pure: the owner talks to a glowing
rectangle for an hour (the phone, seen from the floor), then calls
the dog dramatic for barking at the mailman — who, by the dog's own
count, has attempted to invade the house 312 times. The number is
the punchline and it lands inside one breath.
"""

import os
import sys

# Two stars: the rating is part of the joke, so it comes first, the
# way a real Yelp review leads with its verdict. The complaint is
# hypocrisy measured in dog units — one hour of rectangle-talking
# versus one bark at a repeat invader. Three stars felt generous;
# one star would have made the warm couch spot a lie.
REVIEW = (
    "★★☆☆☆ She talks to her glowing rectangle for an hour, then "
    "calls me dramatic for barking at the mailman, who has "
    "attempted to invade this house 312 times."
)

# The gate accepts 1 to 199 characters of UTF-8 text, not blank.
LIMIT = 199


def validate(text):
    """Check the review against the gate before writing anything."""
    if not text.strip():
        raise ValueError("the review is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the review must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(
            "the review is %d characters; the limit is %d"
            % (len(text), LIMIT)
        )
    return text


def output_directory():
    """Where entry.txt belongs: the grader's /output when present."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    # Local run: keep the artifact beside this file.
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def write_review(directory, text):
    """Write the review plus a trailing newline; return the path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # The grader may read as a different user than the one running us.
    os.chmod(path, 0o644)
    return path


def main():
    review = validate(REVIEW)
    path = write_review(output_directory(), review)
    print("entry.txt written: %d/%d characters -> %s"
          % (len(review), LIMIT, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
