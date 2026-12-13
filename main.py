"""Write a one-line product review of being human to /output/entry.txt.

The review is a single sentence of at most 25 words and closes with a
star rating, as the competition asks.
"""

import os

REVIEW = (
    "Lost the receipt, so I'm stuck with squeaky knees, "
    "a bladder with notifications, and support that only says "
    "'drink water' — ★★☆☆☆"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180


def check(review: str) -> None:
    """Fail loudly if the review breaks the competition's shape."""
    words = review.replace("—", " ").split()
    # The trailing star rating is not a word.
    assert len(words) - 1 <= MAX_WORDS, "review is over 25 words"
    assert len(review) <= MAX_CHARS, "review is over 180 characters"
    assert review.endswith("★★☆☆☆"), "review must close with its stars"
    assert review.count(".") == 0, "keep it to one sentence, no full stops"
    assert "\n" not in review, "review must stay on one line"


def main() -> None:
    check(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
