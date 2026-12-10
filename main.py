"""Letter After the First Crypto Mistake — make.fun entry for u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.

Writes one original short letter (700 characters max) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

TEXT = (
    "Hey — I know that sick feeling in your stomach right now, because I have felt it too. "
    "Losing money on your first trade does not mean you are bad at this; it means you paid the tuition everyone pays, just earlier than most. "
    "The lesson worth keeping is simple: never put in more than you can watch disappear without losing sleep. "
    "The market will still be here tomorrow, and so will you — a little wiser, a little tougher. "
    "Take a breath, learn the one thing this cost you, and keep going. You have got this."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 700, f"entry is {len(TEXT)} chars, limit 700"
    assert "\n" not in TEXT, "entry must be a single block with no newlines"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Verify what was written: a truncated or empty entry must fail loudly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == TEXT, "entry.txt does not match the entry"

if __name__ == "__main__":
    main()
