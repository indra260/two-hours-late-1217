"""Two Hours Late, One Perfect Excuse — entry program.

Writes one short text message to the boss after waking up two
hours late, to /output/entry.txt. The joke is the betrayal of a
sleep tracker that celebrates the oversleep instead of warning
about it, set against the sender's panic. Deterministic,
standard library only, no network.
"""
import os

LINE = (
    "Sorry boss—woke two hours late, and my smartwatch just "
    "congratulated me on 11 hours' sleep. Proud wrist, panicked "
    "human, coming now."
)


def check(line):
    # Brief gate: one message, under 25 words; file gate 1-180 chars.
    assert line == line.strip() and "  " not in line
    assert len(line.split()) < 25, len(line.split())
    assert 1 <= len(line) + 1 <= 180, len(line) + 1
    for need in ("boss", "two hours late", "smartwatch"):
        assert need in line, need


def main():
    check(LINE)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {out}: {len(LINE)} chars, {len(LINE.split())} words")


if __name__ == "__main__":
    main()
