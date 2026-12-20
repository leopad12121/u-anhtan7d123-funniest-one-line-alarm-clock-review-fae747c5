"""Write the one-line entry to entry.txt.

The line is fixed, so every run writes identical bytes.
Brief: Funniest one-line alarm clock review, under 140 characters, read as the review blurb on the snooze button itself.
"""

import os

ENTRY_TEXT = '★★☆☆☆ Wakes me at 6:58 every morning like it caught me stealing; snooze is a 9-minute hostage negotiation.'
CAP = 140


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT
    assert "\n" not in saved
    assert len(saved) < CAP, len(saved)
    print(f"entry delivered: {len(saved)} characters (cap {CAP})")


if __name__ == "__main__":
    main()
