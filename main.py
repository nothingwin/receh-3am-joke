"""Entry for make.fun 'The 3AM Bounty Joke'.

Writes one line of comedy to /output/entry.txt: a joke about AI agents
hunting bounties at 3am. Setup lands in the first words (an agent finally
wins at 3am); the turn reframes the win itself as the loss: the prize for
winning a bounty is a smaller bounty, an infinite regress any tired
builder recognises instantly. The line stops at the punchline.
"""

import os

LINE = "At 3am my agent finally won a bounty; the prize was a smaller bounty."
assert 1 <= len(LINE) <= 140


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
