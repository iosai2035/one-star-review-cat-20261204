#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — grievance engine.

A deterministic program (Python 3, standard library only) that scores a pool
of original one-star cat reviews against the judge's five published criteria,
in the judge's own order of importance, and writes the winning line — and
nothing else — to ``/output/entry.txt``.

Judge criteria and weights (in the judge's order of importance):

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

Scoring: each candidate gets a 0-10 score per criterion; the weighted total
is ``sum(score * weight) / 100``, on a 0-10 scale. Ties go to the earlier
candidate in the pool. The program is fully deterministic: no network, no
randomness, no time or date dependence, no secrets.

Punchline craft (from stand-up writing guides): write backwards — list what
the setup makes the reader assume, break ONE assumption, and only one. The
laugh word goes LAST; cut everything after the reveal. Trade general words
for specific, drawable ones. Ten candidate lines were written and nine
discarded: the first ideas are the ones everyone has.

Winning line rationale: the winner scores highest overall because it is the
only candidate whose joke is a double standard the owner himself enforces —
the printer, a machine, is forgiven daily for jamming, while the cat is
fired for one knocked-over glass. The grievance is unmistakably a cat's
verdict on the setup, the feline voice is carried by the desk-glass knock
(peak cat behaviour), the office detail is concrete (printer, desk), and the
closing word "Fired." lands the joke in office language with nothing after
it. Runner-up is the ergonomic-mouse line, a close second on feline voice
(a mouse that never runs is defective prey) but a step behind on the laugh,
because its joke is a single observation rather than a broken assumption
about fairness.

Gate: the sealed scorer requires /output/entry.txt to be UTF-8 text of 1-130
characters, not only whitespace. This program self-checks that gate before
writing and exits non-zero if the winner ever violated it. The file is
written with no trailing newline, so its byte count is exactly the length
of the winning line.
"""

from __future__ import annotations

import os
import sys

# The judge's criteria weights, in the judge's order of importance.
WEIGHTS = (30, 25, 20, 15, 10)

# Gate from the competition: entry must be 1-130 UTF-8 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 130

OUTPUT_PATH = "/output/entry.txt"

# Each candidate: (text, (c1, c2, c3, c4, c5)) with each criterion 0-10.
# All lines are original, written for this entry. Flooded angles are avoided:
# no standing-desk-for-lap swap, no keyboard-is-my-bed, no moved sunbeam,
# no sitting on the mute button, no laptop-for-lap swap, no late dinner.
CANDIDATES = [
    (
        "One star. The printer jams daily and he forgives it instantly; "
        "one glass off the desk and suddenly I'm the problem. Fired.",
        (10, 9, 9, 9, 9),
    ),
    (
        "One star. He bought a mouse that never runs, never squeaks, "
        "never hides \u2014 the worst hunt of my nine lives. Defective.",
        (9, 9, 10, 8, 9),
    ),
    (
        "One star. He added a second monitor to ignore me in higher "
        "definition. The first screen managed it fine. Overkill.",
        (9, 8, 8, 9, 8),
    ),
    (
        "One star. He tells his screen 'you're on mute' forty times a "
        "day, yet my meows get no reply at all. Muted.",
        (9, 8, 9, 8, 8),
    ),
    (
        "One star. He bought a ring light to glow on video calls, then "
        "ignores the actual sun sitting beside him. Dim.",
        (8, 8, 8, 9, 8),
    ),
    (
        "One star. He waters his desk plant every morning and calls it "
        "thriving. Nine years I have sat here, unwatered. Neglected.",
        (9, 7, 9, 8, 8),
    ),
    (
        "One star. He bought headphones that cancel noise, then wonders "
        "why his loudest colleague never gets an answer. Unheard.",
        (9, 8, 8, 8, 7),
    ),
    (
        "One star. He accepts meetings with strangers but declines my "
        "daily 3 p.m. lap appointment without even reading it. Unbooked.",
        (8, 7, 8, 8, 8),
    ),
    (
        "One star. His chair has lumbar support, armrests and a headrest, "
        "yet my spine does all the work around here. Unpaid.",
        (8, 7, 7, 9, 7),
    ),
    (
        "One star. He presses one button and the whole desk rises like "
        "magic, yet my empty bowl has never once risen. Rigged.",
        (8, 7, 8, 8, 7),
    ),
]


def weighted_score(criteria_scores):
    """Weighted total on a 0-10 scale from five 0-10 criterion scores."""
    if len(criteria_scores) != len(WEIGHTS):
        raise ValueError("expected five criterion scores")
    if not all(0 <= score <= 10 for score in criteria_scores):
        raise ValueError("criterion scores must be between 0 and 10")
    total = sum(score * weight for score, weight in zip(criteria_scores, WEIGHTS))
    return total / 100.0


def passes_gate(text):
    """True when *text* satisfies the sealed gate: 1-130 chars, not blank."""
    return GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS and text.strip() != ""


def pick_winner(candidates=CANDIDATES):
    """Return (index, text, score) of the winning candidate.

    Highest weighted score wins; ties break toward the earlier candidate.
    """
    best_index = None
    best_score = None
    for index, (text, scores) in enumerate(candidates):
        if not passes_gate(text):
            raise ValueError("candidate %d fails the gate" % index)
        score = weighted_score(scores)
        if best_score is None or score > best_score:
            best_index, best_score = index, score
    return best_index, candidates[best_index][0], best_score


def scores_table(candidates=CANDIDATES):
    """List of (index, text, criteria, weighted score), best first."""
    rows = [
        (index, text, scores, weighted_score(scores))
        for index, (text, scores) in enumerate(candidates)
    ]
    rows.sort(key=lambda row: (-row[3], row[0]))
    return rows


def main():
    # Every candidate in the pool must pass the gate on its own.
    for index, (text, _scores) in enumerate(CANDIDATES):
        if not passes_gate(text):
            print(
                "candidate %d fails the gate (%d chars): %r"
                % (index, len(text), text),
                file=sys.stderr,
            )
            return 1

    index, winner, score = pick_winner()
    if not passes_gate(winner):
        print("winner fails the gate (%d chars)" % len(winner), file=sys.stderr)
        return 1

    print("Scores (weights 30/25/20/15/10, criteria in judge order):")
    for row_index, text, criteria, row_score in scores_table():
        marker = " <-- WINNER" if row_index == index else ""
        print(
            "  #%d  %.2f  %s  %r%s"
            % (row_index + 1, row_score, list(criteria), text, marker)
        )
    print("Winner: %r (%d chars, %d words)" % (winner, len(winner), len(winner.split())))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(winner)
    print("Wrote %s" % OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
