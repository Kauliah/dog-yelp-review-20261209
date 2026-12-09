#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

A program that puts a dog behind the keyboard and lets it rate ordinary
life. The dog reviews the kitchen floor after a piece of dropped cheese:
the floor caught the cheese, served it at mouth height, and never once
made the dog sit first. Dog logic all the way down -- smells and snacks
drive the verdict, and the star rating is part of the joke: the floor is
the best restaurant in the house.

The entry is one short review, written to /output/entry.txt. It must stay
a single line of 1 to 200 characters, because that is what the gate
checks, and the judge compares it two at a time against other dogs'
reviews, weighing dog logic before the punchline.
"""

import argparse
import os
import sys

# The review, built from its parts so each beat of the joke is visible:
# the stars, the subject, the dog's evidence, and the closing verdict
# that re-reads the whole review as a restaurant recommendation.
STARS = "\u2605\u2605\u2605\u2605\u2605"  # five stars, part of the joke

SUBJECT = "The kitchen floor"

EVIDENCE = (
    "caught my cheese, served it at mouth height, "
    "and never once made me sit first"
)

VERDICT = "Best restaurant in the house"

CLOSER = "would drop food here again"

MIN_CHARS = 1
MAX_CHARS = 200


def build_review() -> str:
    """Assemble the one-line review from its parts.

    The order is the joke's order: stars first, then the subject, then
    the evidence (what the floor did for the dog), then the verdict that
    turns the floor into a restaurant, then the closer that lands the
    punchline by re-reading everything before it.
    """
    review = (
        f"{STARS} {SUBJECT} {EVIDENCE}. "
        f"{VERDICT} \u2014 {CLOSER}."
    )
    return review


def validate(review: str) -> list[str]:
    """Check the review against the gate: one line, 1-200 characters."""
    problems: list[str] = []
    if not review.strip():
        problems.append("review is empty or only whitespace")
    if len(review) < MIN_CHARS or len(review) > MAX_CHARS:
        problems.append(
            f"review is {len(review)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in review.strip():
        problems.append("review must be a single line")
    return problems


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse the command line: where to write the review."""
    parser = argparse.ArgumentParser(
        description="Write a dog's one-line Yelp review to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default="/output",
        help="directory to write entry.txt into (default: /output)",
    )
    return parser.parse_args(argv)


def main(output_dir: str = "/output") -> int:
    review = build_review()
    problems = validate(review)
    if problems:
        for problem in problems:
            print(f"invalid review: {problem}", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(review)

    print(review)
    print(f"({len(review)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(parse_args().output_dir))
