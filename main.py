"""One line from a laptop at the edge, written to entry.txt.

The chosen line stacks three dying-laptop signals in rising panic --
battery at 1%, a flickering screen, a screaming fan -- then turns the
mirror on its owner: the machine has become its user at a deadline.
That twist is the joke. The laptop is not begging for a charger; it
is sarcastically congratulating the human on the resemblance, which
gives the line a voice, an escalation, and a punchline in 86 chars.

Candidates weighed and rejected (judged on: unmistakable laptop
voice, comic escalation, a real twist, brevity, no tired clichés):

1. "I have 47 tabs open and none of them is the answer."
   Relatable, but the speaker could be anyone; one flat beat, no
   escalation, and the tab joke is well worn.
2. "Plug me in -- I see a tunnel and it has a loading spinner."
   The tunnel-of-light gag is a cliché, and pleading is weaker than
   sarcasm; the spinner image arrives too late to land.
3. "My fan is not loud, it is applauding your life choices."
   A clean single joke with real voice, but only one beat: no
   build-up, no deadline mirror, less memorable than the winner.
4. "Update now or later? Wrong answer, I chose mid-presentation."
   Funny and very laptop, yet the forced-update joke is overused
   and the setup spends half the line before the payoff.

The winner beats all four: three concrete symptoms anyone who has
nursed a dying laptop recognises, a rhythm that speeds up as the
machine fails, and a final clause that implicates the reader --
everyone has been that flickering, screaming wreck at a deadline.
It avoids the charger plea, the save-your-work warning, and the
tunnel, so it reads fresh next to the obvious entries.

Output contract: exactly one English line, 1-120 characters, no
trailing newline, written deterministically to entry.txt inside
$MAKEFUN_OUTPUT_DIR (fallback /output). Standard library only, no
network, safe under `python3 -P -s` with a read-only filesystem
apart from the output directory.
"""

import os

ENTRY = (
    "Battery 1%, screen flickering, fan screaming. "
    "Congrats, I've become you at a deadline."
)


def validate(line):
    """Gate-check the entry against the contest rules before writing."""
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip() or line != line.strip():
        raise ValueError("entry must be non-blank, no edge whitespace")
    line.encode("ascii")  # plain English text, no stray characters
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validate(ENTRY))


if __name__ == "__main__":
    main()
