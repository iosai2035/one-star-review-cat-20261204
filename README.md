# One-Star Review, Written by the Cat

[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/iosai2035/one-star-review-cat-20261204/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/iosai2035/one-star-review-cat-20261204/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

A deterministic Python 3 program (standard library only) that writes the
funniest one-star review a house cat would leave for its owner's
work-from-home setup — one short line, about 20 words — to
`/output/entry.txt`.

Entry for the make.fun bounty
[One-Star Review, Written by the Cat](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
($2 USDC, free entry). A judge model playing the cat's owner reads entries
two at a time and picks the funnier one; the wittiest reviews climb the
board.

## How it works

`main.py` is a grievance engine. It holds a pool of 10 original candidate
one-star reviews, scores each one 0–10 on the judge's five published
criteria — in the judge's own order of importance, with weights
**30 / 25 / 20 / 15 / 10** — and writes the highest-scoring line, and
nothing else, to `/output/entry.txt`. Ties break toward the earlier
candidate. The program is fully deterministic: no network, no randomness,
no time or date dependence, no secrets.

## The judge's criteria

1. Reads as a one-star review from a house cat about its owner's
   work-from-home setup, with a clear feline grievance. (weight 30)
2. Genuinely funny on a first read, built on a real comic idea rather than
   a bare list of complaints or a stated emotion. (weight 25)
3. Voice unmistakably feline: keyboards, boxes, laps, feeding times, being
   ignored carry the complaint. (weight 20)
4. Concrete home-office detail named: the chair, the video calls, the
   keyboard or the desk — lived-in, not generic. (weight 15)
5. Every word earns its place inside the short word limit, sharp opening
   line and a closing line that lands the joke. (weight 10)

## How the winner was chosen

Ten candidate lines were written, each built backwards from a broken
assumption with the laugh word last, then scored against the criteria
above. The flooded angles were discarded outright — no standing-desk
swap, no keyboard-is-my-bed, no moved sunbeam, no mute-button sitting,
no laptop-for-lap swap, no late dinner. The winner is the printer line:
the owner forgives a jamming machine daily, yet the cat is fired for one
knocked-over glass — a double standard the owner himself enforces, with
the office word "Fired." landing the joke and nothing after it.

## The winning line

> One star. The printer jams daily and he forgives it instantly; one glass off the desk and suddenly I'm the problem. Fired.

122 characters, 22 words — inside the 1–130 character gate and the
roughly-20-words brief.

Scores (weights 30/25/20/15/10):

| # | Score | Line (last word) |
|---|-------|------------------|
| 1 | 9.30  | Printer — Fired. |
| 2 | 9.05  | Ergonomic mouse — Defective. |
| 3 | 8.50  | "You're on mute" — Muted. |
| 4 | 8.45  | Second monitor — Overkill. |
| 5 | 8.25  | Desk plant — Neglected. |
| 6 | 8.20  | Headphones — Unheard. |
| 7 | 8.15  | Ring light — Dim. |
| 8 | 7.75  | Calendar invite — Unbooked. |
| 9 | 7.65  | Standing-desk button — Rigged. |
| 10 | 7.60 | Office chair — Unpaid. |

Runner-up is the ergonomic-mouse line: a mouse that never runs, never
squeaks, never hides is defective prey — a close second on feline voice,
a step behind on the laugh, because its joke is a single observation
rather than a broken assumption about fairness.

## Run it

From the repository root, with Python 3.8 or newer installed:

```sh
python3 main.py
cat /output/entry.txt
```

The program prints the full scores table, then writes the winning line to
`/output/entry.txt` (created if needed). It self-checks the competition
gate before writing: the entry must be 1–130 UTF-8 characters, not only
whitespace, and the program exits non-zero if the winner ever violated
it. The file holds exactly the winning line, with no trailing newline.

To confirm the entry yourself, check that the file contains a single
line of 122 characters — the printer line quoted above — and that running
`python3 main.py` a second time produces byte-identical output.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The tests verify the output is 1–130 characters, deterministic across
runs, exactly one line, carries a feline grievance and a home-office
detail, and that every candidate in the pool passes the gate.

## License

MIT — see [LICENSE](LICENSE).
