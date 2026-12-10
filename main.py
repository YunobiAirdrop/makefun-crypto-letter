"""make.fun entry: Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one fixed, deterministic short letter to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The letter is a constant string: every run produces
byte-identical output.
"""

import os

LETTER = (
    "Dear Dani,\n"
    "\n"
    "I know that hot, sick feeling. The night I sent $180 to the wrong "
    "network, I refreshed my wallet 41 times, like the 42nd refresh would "
    "apologize and send it back. It never did. I sat on the bathroom floor "
    "at 2:14 a.m., too ashamed to tell anyone.\n"
    "\n"
    "Take this from me, not a chart: you didn't lose it because you're "
    "stupid. You lost it because you rushed, and rushing is what this "
    "stuff punishes, every time. Slow is the whole "
    "skill. Read the address out loud. Send $1 first, wait for it to "
    "land. Boring beats sorry. I still do it that way.\n"
    "\n"
    "You're still who I trust with my spare key, Dani. This was "
    "tuition, not a verdict. Sleep tonight. Tomorrow we look together, "
    "slowly.\n"
    "\n"
    "— Raka"
)


def main() -> None:
    # Self-check against the sealed gate: UTF-8 text, 1-700 characters.
    assert 1 <= len(LETTER) <= 700, "letter length outside 1-700 characters"
    assert LETTER.strip(), "letter must not be only whitespace"
    LETTER.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
