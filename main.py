"""Funniest One-Line Review of Being Human Wins.

Writes one product review of being human to /output/entry.txt.
The review is fixed here so every run writes the same bytes; the
harness provides /output.
"""

from pathlib import Path

# One mechanism only: decades of ownership, first-day operation.
# The cheek bite is the witness detail, "first-time user" is the
# punch, and the two stars close the review as part of the joke.
ENTRY = (
    "I have owned this body for decades and still bite my cheek "
    "like a first-time user. ★★☆☆☆"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
