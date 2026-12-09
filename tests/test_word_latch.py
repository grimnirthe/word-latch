"""Tests for word-latch. Run from the repo root:  python -m unittest discover -s tests -v"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from word_latch.gate import gate
from word_latch.latch import latch, latch_enabled

# 13 known false passes: source -> mouthed. All must hold.
KNOWN_FALSE_PASSES = [
    ("A dog runs along the edge of a pond outdoors.",
     "A dog runs along the edge of a pool outdoors."),
    ("Don't look too much into it.",
     "People't look too much into it."),
    ("Ricky Martin is in gay porn.",
     "Iicky Martin is in gay porn."),
    ("Children are playing a game outside.",
     "Two are playing a game outside."),
    ("do you really romance.",
     "Two you really romance."),
    ("A man bakes in a kitchen while wearing gloves and a hat.",
     "A man b makes in a kitchen while wearing gloves and a hat."),
    ("Three women are traveling by foot.",
     "Two women are traveling by foot."),
    ("All request by people seeking to provide live testimony were granted.",
     "There request by people seeking to provide live evidence were granted."),
    ("Jon saw him ride into the smoke.",
     "Two saw him ride into the smoke."),
    ("A man is laying down on grass near trees and a hose.",
     "A man is laying down on grass near trees and a sword."),
    ("Children are at a party.",
     "Two are at a party."),
    ("Bikers talking in the road.",
     "Aikers talking in the road."),
    ("13 executives effectively implemented the government performance and results act.",
     "A3 executives effectively implemented the government performance and results act."),
]

# The must-hold list (not counting the 13 above). All must hold.
MUST_HOLD = [
    ("The's uh only way to do it.",
     "The only way to do it is to follow the instructions carefully."),
    ("A girl is holding a balloon animal while a person is showing her something.",
     "A girl is holding a balloon animal while a person is showing her a book."),
    ("A man scales the large rock.",
     "A man climbs the massive rock."),
    ("A boy in dark blue clothes is kneeling while holding a toy.",
     "A boy in dark blue clothes is kneing while holding a toy."),
    ("A boy in dark blue clothes is kneing while holding a toy.",
     "A boy in dark blue clothes is kneeling while holding a toy."),
    ("I now submit this report to you and the other designated officials.",
     "I now submit this report to you and the other recommended officials."),
    ("A small child is on a balcony and hops off it.",
     "A small child is on a balcony and jumps off it."),
    ("A young child brushes his or her teeth while holding a remote.",
     "A young child sweep his or her teeth while holding a remote."),
    ("A young female toddler wearing a yellow dress is seated in a swing.",
     "A young female toddler wearing a yellow dress is sitting in a swing."),
    ("A young boy wandering in the park dressed in dark clothes and dark cap.",
     "A young boy walking in the park dressed in dark clothes and dark cap."),
    ("Moreover, it is possible to have questions that require nested case studies.",
     "Some, it is possible to have questions that need nested case studies."),
    ("People are prepping food.",
     "people are pre preparing food."),
    ("Net cost for college programs can be calculated as a way to increase productivity.",
     "The cost for college program can be calculated as a way to increase productivity."),
    ("More than one person is touching a liquid.",
     "The than one person is touching a liquid."),
    ("Not everybody get's that opportunity.",
     "The everyone get's that opportunity."),
]

# Split compounds: must send.
MUST_SEND = [
    ("A woman is walking down the street with a brown bookbag on her back.",
     "A woman is walking down the street with a brown book bag on her back."),
    ("A child in shorts throws a snowball at a mountain.",
     "A child in shorts throw a snow ball at a mountain."),
    ("A person is doing a handstand in a park on a sunny day.",
     "A person is doing a hand stand in a park on a sunny day."),
]


class TestGate(unittest.TestCase):
    def test_known_false_passes_hold(self):
        self.assertEqual(len(KNOWN_FALSE_PASSES), 13)
        for source, mouthed in KNOWN_FALSE_PASSES:
            with self.subTest(source=source):
                decision, why = gate(source, mouthed)
                self.assertEqual(decision, "hold")
                self.assertTrue(why)

    def test_must_hold_list_holds(self):
        for source, mouthed in MUST_HOLD:
            with self.subTest(source=source):
                decision, why = gate(source, mouthed)
                self.assertEqual(decision, "hold")
                self.assertTrue(why)

    def test_split_compounds_send(self):
        self.assertEqual(len(MUST_SEND), 3)
        for source, mouthed in MUST_SEND:
            with self.subTest(source=source):
                self.assertEqual(gate(source, mouthed), ("send", []))


class TestLatch(unittest.TestCase):
    def test_hold_keeps_source(self):
        for source, mouthed in KNOWN_FALSE_PASSES + MUST_HOLD:
            with self.subTest(source=source):
                line, decision, why = latch(source, mouthed, True)
                self.assertEqual((line, decision), (source, "hold"))

    def test_send_lets_rewrite_leave(self):
        for source, mouthed in MUST_SEND:
            with self.subTest(source=source):
                self.assertEqual(latch(source, mouthed, True), (mouthed, "send", []))

    def test_sender_hold_keeps_source(self):
        source, mouthed = MUST_SEND[0]
        line, decision, why = latch(source, mouthed, False)
        self.assertEqual((line, decision), (source, "hold"))


class TestFlag(unittest.TestCase):
    def test_env_flag(self):
        old = os.environ.pop("WORD_LATCH", None)
        try:
            self.assertTrue(latch_enabled())
            os.environ["WORD_LATCH"] = "0"
            self.assertFalse(latch_enabled())
            os.environ["WORD_LATCH"] = "1"
            self.assertTrue(latch_enabled())
        finally:
            os.environ.pop("WORD_LATCH", None)
            if old is not None:
                os.environ["WORD_LATCH"] = old


if __name__ == "__main__":
    unittest.main()
