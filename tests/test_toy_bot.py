import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples"))
import toy_bot as t  # noqa: E402


class Toy(unittest.TestCase):
    def test_killed(self):
        self.assertEqual(t.killed(False), "position +1, result -15, still open")
        self.assertEqual(t.killed(True), "position +0, result -5, closed")

    def test_lost_answer(self):
        self.assertEqual((t.lost_answer(False), t.lost_answer(True)), ("wanted +1, has +2", "wanted +1, has +1"))

    def test_reconnect(self):
        self.assertEqual((t.reconnect(False), t.reconnect(True)), ("wanted 0, has -1", "wanted 0, has +0"))

    def test_rejected(self):
        self.assertNotIn("ALARM", t.rejected(False))
        self.assertIn("ALARM", t.rejected(True))

    def test_control_the_careless_bot_is_fine_when_nothing_breaks(self):
        b = t.Broker()
        b.order(+1)
        for p in t.PRICES[1:]:
            b.move(p)
            if b.position and p <= 96:
                b.order(-1)
        self.assertEqual(b.line(), "position +0, result -5, closed")


if __name__ == "__main__":
    unittest.main()
