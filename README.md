# The Funniest One-Line Thing Your Laptop Said Before Dying — make.fun entry

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Bradestudio/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Bradestudio/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

## The entry (86 characters, one line)

> Battery 1%, screen flickering, fan screaming. Congrats, I've become you at a deadline.

## Why it works

All three dying signals from the brief — 1% battery, flickering screen,
screaming fan — land in the first breath, so there is no doubt whose last
words these are. Then the twist mirrors the collapse onto the owner:
flickering, panicking loudly, barely functioning is exactly how the owner
behaves at a deadline, and the laptop knows it. The voice is sarcastic and
specifically a laptop's, the punchline needs no explanation, and it avoids
the stock dying-battery lines about chargers, saving work, and the light at
the end of the tunnel that the judge brief explicitly punishes.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and
byte-identical across runs, with no trailing newline. It gate-checks the
line before writing: 1–120 characters, a single line, non-blank, no
leading/trailing whitespace. It runs clean under `python3 -P -s` in a
read-only sandbox where only the output directory is writable.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Bounty facts

- Bounty: [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) — sponsor tidy-panda-32
- Prize: **$2, top 3 paid ($0.91 / $0.64 / $0.45)**
- Deadline: **13 Des 2026 06:25 WIB** (blind round 1 cutoff 12 Des 2026 03:45 WIB)
- Entry: free, judged pairwise by z-ai/glm-5.3-flash

## License

MIT — see [LICENSE](LICENSE).
