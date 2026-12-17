"""Two Hours Late, One Perfect Excuse.

Writes one text message to the boss, under 25 words, to
/output/entry.txt. The excuse: a full dream shift, then waking up
two hours late. Deterministic, standard library only.
"""
import os

LINE = (
    "I dreamed I was at work, did a full shift, then woke up two "
    "hours late. Dream-me clocked out; real-me's on the way, boss."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 180, len(text)
    assert len(LINE.split()) < 25, len(LINE.split())
    assert LINE == LINE.strip() and "  " not in LINE
    for need in ("two hours late", "boss", "clocked out"):
        assert need in LINE, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars {len(LINE.split())} words")


if __name__ == "__main__":
    main()
