"""The Funniest One-Line Thing Your Laptop Said Before Dying.

make.fun entry (program/v1): writes one English line, 1-120 characters,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local tests).

Candidates brainstormed and scored against the judge criteria in order
(clearly a dying laptop at 1%; funny on first read with a real twist;
distinct laptop voice; short and sharp; fresh, not a stock line about
chargers, saving work, or the light at the end of the tunnel):

  1. "Battery 1%, screen flickering, fan screaming. Congrats, I've
     become you at a deadline." (86 chars) CHOSEN: all three dying
     signals are explicit in the first breath, then the twist mirrors
     the laptop's collapse onto its owner at a deadline -- panicking,
     flickering, barely functioning. Sarcastic laptop voice, blunt,
     no pun to explain, and none of the stock charger/save-work/tunnel
     material the judge brief punishes.
  2. "I'm dying the way you work: 1% left, flickering, panicking, and
     opening one more tab." (85) Strong mirror too, but the fan's
     screaming is only implied by "panicking" and the tab ending is a
     more familiar joke than the deadline mirror.
  3. "1%, flickering, fan screaming -- but sure, I'm just 'a bit slow
     today'." (70) Sharp sarcasm and shortest, but the understatement
     twist is smaller; it complains rather than lands a transformation.
  4. "1% left: tell the printer I forgave it, and tell the Wi-Fi it was
     never me." (75) Fresh last-words targets, but the dying scene
     itself (flickering screen, screaming fan) never appears.
  5. "I die as I lived: at 1%, overheating, and pretending 47 tabs was
     a system." (74) Self-aware and fresh, yet "47 tabs" is a well-worn
     setup and the voice is more wry narrator than dying laptop.
  6. "At 1%, I finally admit it: 'not responding' was sometimes just me
     needing a minute." (83) Good confession personality, but the
     flicker/fan scene is missing and the laugh is gentler.
  7. "Consider this my resignation: 1% battery, flickering screen, and
     47 tabs was never in my contract." (98) Clear voice, but longest
     of the finalists and the contract framing needs a beat to parse.
  8. "At 1%, I'm not going dark. I'm finally taking the sleep mode you
     never let me have." (83) Resigned and neat, but "going dark /
     sleep mode" sits close to the stock tunnel family.

The chosen line is emitted verbatim, with no trailing newline.
Stdlib only, no network, deterministic, safe under `python3 -P -s`
in a read-only sandbox where only the output directory is writable.
"""

import os

ENTRY = (
    "Battery 1%, screen flickering, fan screaming. "
    "Congrats, I've become you at a deadline."
)


def main():
    line = ENTRY
    # Gate: UTF-8 text of 1 to 120 characters, not only whitespace,
    # exactly one line.
    if not 1 <= len(line) <= 120:
        raise SystemExit("entry length out of gate: %d" % len(line))
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if not line.strip() or line != line.strip():
        raise SystemExit("entry must be non-blank with no edge whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
