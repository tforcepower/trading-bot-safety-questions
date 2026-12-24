# trading-bot-safety-questions

Your trading bot passed the backtest. Twelve questions about what the program does when things break, and a sheet to grade your own answers before real money.

**This is about software engineering. It is not trading, investment or financial advice, it recommends no strategy and no product, and it makes no claim about any result. Trading futures and other leveraged products can lose more than you put in.**

## The problem

A strategy decides when to trade. The program around it decides what happens when the connection drops, an order vanishes, or you log in from your phone. A backtest tests only the first part.

## The twelve questions

| # | Question |
|---|---|
| **The protective stop** | |
| 1 | Where does the stop live? If it exists only inside your program, it dies with your program. |
| 2 | What if the price is already past the stop when you try to place it? |
| 3 | What if the stop is rejected, or never shows as working? |
| **Losing the connection** | |
| 4 | Can you tell a network drop from a login somewhere else? |
| 5 | After a reconnect, does the program act on a fresh read, or on what it knew before? |
| 6 | What does it do with an order whose fate it never saw? |
| **The person in the loop** | |
| 7 | Can the owner stop everything, in any state of the program? |
| 8 | What if the owner trades by hand in the same account? |
| 9 | Who can change a limit, and is every change recorded? |
| **Evidence** | |
| 10 | Is every order tied to its signal, its time and its fill in one record? |
| 11 | Do the logs keep account numbers and credentials out? |
| 12 | Has every answer been tested on a paper account, with the failure made to happen? |

The questions are open on purpose. The right answer depends on your product, your broker and your program.

## Grade yourself

For each question, one word:

- **tested**: you made the failure happen, on paper, and read the record of what the program did;
- **designed**: there is a rule, but nobody has seen it run;
- **unknown**: nobody has asked the question yet.

Copy `templates/my-answers.csv`, fill it in, and run:

```
python3 tools/grade.py templates/my-answers.csv
python3 tools/grade.py examples/half-done.csv
```

Python 3.9 or newer, no other packages. The tool counts, lists what is missing, and refuses the word "tested" when no test date and no record is named. It connects to nothing and reads nothing but this one file.

## Test one failure at a time

`templates/failure-test.md` is a one-page plan for one test: what you break, what you expect, written down before you break it, and what the record shows afterwards. Use a paper account. Pull the network, kill the process, log in from another device.

## See four things break

```
python3 examples/toy_bot.py
```

An invented broker, invented prices and two bots with the same strategy. The program is killed, the stop is rejected, the answer to an order is lost, the owner closes the position by phone. Read the two results of each test.

## What is in this repository

| Path | What it is |
|---|---|
| `templates/my-answers.csv` | The sheet for your answers |
| `templates/failure-test.md` | The plan for one failure test |
| `tools/grade.py` | Counts your answers and shows the gaps |
| `examples/half-done.csv` | A made-up sheet that is not ready |
| `examples/toy_bot.py` | A toy with an invented broker: four things break, once with a careless bot and once with a careful one |
| `tests/` | `python3 -m unittest discover tests` |

## Limits

- Twelve questions are a start, not a complete safety review.
- The toy fills every order at once and knows no real market. It shows how a program fails, not what to trade.
- Paper fills are simulated. Real fills, delays and rejections differ.
- "12 of 12 tested" means that you looked. It does not mean that the program is safe, and it says nothing about profit.

## Licence

MIT. See [LICENSE](LICENSE). The software comes without any warranty.
