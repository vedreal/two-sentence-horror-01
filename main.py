"""Two-sentence horror.

Entry for the make.fun bounty
u-suroto-two-sentence-horror-acea9253.

The story: a dentist finds a second row of teeth growing
behind a little girl's own teeth, already adult-sized. The
second sentence turns it: he asks, very quietly, who has
been chewing her food for her. The first sentence is strange;
the second makes it worse, because the teeth are not just
growing, they are being used, by something the reader never
sees. Nothing is explained and nothing is shown — the horror
is the question, left unanswered, in two precise sentences.

The program writes the single story to /output/entry.txt.
"""

import os

ENTRY = (
    "The dentist found a second row of teeth growing behind "
    "my daughter's, already adult-sized. He asked me, very "
    "quietly, who had been chewing her food for her."
)


def _sentence_count(text: str) -> int:
    return sum(text.count(mark) for mark in ".!?")


def main() -> None:
    story = ENTRY.strip()
    if not story:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(story) <= 400:
        raise ValueError(f"entry must be 1-400 chars, got {len(story)}")
    if _sentence_count(story) != 2:
        raise ValueError("entry must be exactly two sentences")
    if story[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)


if __name__ == "__main__":
    main()
