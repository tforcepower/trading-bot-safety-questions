#!/usr/bin/env python3
"""toy_bot.py: four things that break, shown on a toy.

  python3 examples/toy_bot.py          all four
  python3 examples/toy_bot.py 2        only the second one

The broker, the prices and the bots are invented and live inside this file. Nothing is connected, nothing is traded,
and no line in here is advice. Each test runs the same bad moment twice: once with a careless bot, once with a careful one.
"""
import sys

PRICES = [100, 98, 95, 90, 85]   # an invented bad day


class Broker:
    """a toy: one product, orders fill at once"""

    def __init__(self):
        self.price, self.position, self.entry, self.stop, self.result = PRICES[0], 0, None, None, 0

    def order(self, amount):
        if self.position == 0:
            self.entry = self.price
        elif self.position * amount < 0:
            self.result += (self.price - self.entry) * self.position
        self.position += amount

    def place_stop(self, level):
        if self.price <= level:
            return "REJECTED: the price is already past the stop"
        self.stop = level
        return "working"

    def move(self, price):
        self.price = price
        if self.stop is not None and self.position > 0 and price <= self.stop:
            self.order(-self.position)
            self.stop = None

    def line(self):
        open_loss = (self.price - self.entry) * self.position if self.position else 0
        return f"position {self.position:+d}, result {self.result + open_loss:+d}" + (", still open" if self.position else ", closed")


def killed(careful):
    """Question 1. The program dies after the second price. The stop is at 96."""
    b = Broker()
    b.order(+1)
    if careful:
        b.place_stop(96)                     # the stop rests at the broker
    alive = True
    for p in PRICES[1:]:
        b.move(p)
        if alive and not careful and p <= 96:
            b.order(-1)                      # the stop is a line in the program
        if p == 98:
            alive = False                    # the program is killed here
    return b.line()


def lost_answer(careful):
    """Question 6. The order reaches the broker. The answer never comes back."""
    b = Broker()
    b.order(+1)                              # filled, but the bot does not know
    if careful:
        if b.position == 0:                  # ask first
            b.order(+1)
    else:
        b.order(+1)                          # "no answer, so send it again"
    return f"wanted +1, has {b.position:+d}"


def reconnect(careful):
    """Questions 5 and 8. The line is down. The owner closes the position by phone. Then the bot comes back."""
    b = Broker()
    b.order(+1)
    remembered = b.position
    b.order(-1)                              # the owner, by phone
    known = b.position if careful else remembered
    if known > 0:
        b.order(-known)                      # the bot wants to close "its" position
    return f"wanted 0, has {b.position:+d}"


def rejected(careful):
    """Questions 2 and 3. The price falls to 95 before the stop at 96 is placed."""
    b = Broker()
    b.order(+1)
    b.move(95)
    answer = b.place_stop(96)
    if careful:
        return f"{answer}\n                 ALARM: position {b.position:+d} without a stop. The owner is called, nothing new is opened."
    return f"{answer}\n                 (one line in a log file, and the bot carries on)"


TESTS = [("the program is killed", killed), ("the stop is rejected", rejected),
         ("the answer to an order is lost", lost_answer), ("the owner closed it by phone", reconnect)]


def main(argv):
    wanted = [int(a) for a in argv] or range(1, len(TESTS) + 1)
    for n in wanted:
        name, test = TESTS[n - 1]
        print(f"TEST {n}: {name}")
        print(f"  careless bot:  {test(False)}")
        print(f"  careful bot:   {test(True)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
