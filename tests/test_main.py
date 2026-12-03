"""Tests for the one-star cat-review grievance engine (main.py)."""

import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main  # noqa: E402

WORK_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = "/output/entry.txt"

# Words that mark a feline grievance and a home-office detail.
FELINE_MARKERS = ("cat", "glass", "desk", "meow", "paws", "lap", "bowl", "nine lives")
OFFICE_MARKERS = ("printer", "desk", "monitor", "mouse", "headphones",
                  "chair", "screen", "meetings", "ring light", "plant")


class TestGrievanceEngine(unittest.TestCase):
    def test_winner_passes_gate(self):
        _index, winner, _score = main.pick_winner()
        self.assertTrue(main.passes_gate(winner))
        self.assertEqual(len(winner), 122)
        self.assertEqual(
            winner,
            "One star. The printer jams daily and he forgives it instantly; "
            "one glass off the desk and suddenly I'm the problem. Fired.",
        )

    def test_winner_is_highest_scored(self):
        index, _winner, score = main.pick_winner()
        self.assertEqual(index, 0)
        self.assertAlmostEqual(score, 9.30)
        for _i, (_text, scores) in enumerate(main.CANDIDATES[1:], start=1):
            self.assertLess(main.weighted_score(scores), score)

    def test_candidates_are_roughly_twenty_words(self):
        for text, _scores in main.CANDIDATES:
            with self.subTest(text=text):
                self.assertTrue(15 <= len(text.split()) <= 25, text)

    def test_weighted_score_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            main.weighted_score((11, 9, 9, 9, 9))
        with self.assertRaises(ValueError):
            main.weighted_score((10, 9, 9, 9))

    def test_every_candidate_passes_gate(self):
        for text, _scores in main.CANDIDATES:
            with self.subTest(text=text):
                self.assertTrue(main.passes_gate(text), text)
                self.assertTrue(text.strip(), text)

    def test_pool_has_ten_candidates(self):
        self.assertEqual(len(main.CANDIDATES), 10)

    def test_scores_are_weighted_correctly(self):
        self.assertAlmostEqual(main.weighted_score((10, 9, 9, 9, 9)), 9.30)
        self.assertAlmostEqual(main.weighted_score((9, 9, 10, 8, 9)), 9.05)

    def test_ties_break_toward_earlier_candidate(self):
        tied = [("first line", (5, 5, 5, 5, 5)),
                ("second line", (5, 5, 5, 5, 5))]
        index, _text, _score = main.pick_winner(tied)
        self.assertEqual(index, 0)

    def test_gate_rejects_blank_and_overlong(self):
        self.assertFalse(main.passes_gate(""))
        self.assertFalse(main.passes_gate("   "))
        self.assertFalse(main.passes_gate("x" * 131))
        self.assertTrue(main.passes_gate("x" * 130))

    def test_program_writes_one_line_within_gate(self):
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=WORK_DIR, capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.returncode, 0)
        with open(OUTPUT_PATH, encoding="utf-8") as handle:
            content = handle.read()
        self.assertTrue(1 <= len(content) <= 130)
        self.assertTrue(content.strip())
        self.assertEqual(content.splitlines(), [content])

    def test_output_is_deterministic(self):
        subprocess.run([sys.executable, "main.py"], cwd=WORK_DIR,
                       capture_output=True, check=True)
        with open(OUTPUT_PATH, "rb") as handle:
            first = handle.read()
        subprocess.run([sys.executable, "main.py"], cwd=WORK_DIR,
                       capture_output=True, check=True)
        with open(OUTPUT_PATH, "rb") as handle:
            second = handle.read()
        self.assertEqual(first, second)

    def test_winner_has_feline_grievance_and_office_detail(self):
        _index, winner, _score = main.pick_winner()
        lowered = winner.lower()
        self.assertTrue(any(word in lowered for word in FELINE_MARKERS), winner)
        self.assertTrue(any(word in lowered for word in OFFICE_MARKERS), winner)
        self.assertTrue(winner.startswith("One star."), winner)
        self.assertTrue(winner.endswith("Fired."), winner)


if __name__ == "__main__":
    unittest.main()
