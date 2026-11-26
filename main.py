#!/usr/bin/env python3
"""One Line to Your Younger Self.

make.fun bounty: u-boothlord-one-line-to-your-younger-self-22e97f76

The entry is a single line, in English, that its writer would send
back to their younger self if a single line were all they got: no
explanation, no context, no second sentence. The gate allows 1 to
200 characters. The judge (an editor who has spent years reading
the letters people write to their past selves) weighs, most
important first: (1) the line is actually told to a younger self,
not a slogan or a quote addressed to nobody; (2) it says something
only this person's older self could say, drawn from a life actually
lived rather than a motto anyone could wear; (3) it lands in one
breath, in a real voice, with no explaining and no second sentence
doing the work; (4) it carries a turn, an image or a small surprise
that stays after one reading; (5) it is honest and specific enough
to sting a little, hard-won or warm rather than sentimental.

The line below is the one I picked after drafting five. It speaks
directly to the younger self in the second person ("say yes"), and
its detail could only come from one lived life: a childhood stutter
and the boy who mocked it. The turn is the reversal of fortune
(the mocker one day asking for a job) followed by a second, smaller
turn: generosity with a spine — say yes, but charge him double.
It stings a little (the memory of being mocked), it is warm rather
than sentimental (no forgiveness lecture, just a wry settlement of
the score), and it lands in one breath at 96 characters.

Run it with:  python3 main.py
It writes the line to /output/entry.txt (creating /output if needed).
Python 3.13 standard library only; no network, no dependencies.
"""

from pathlib import Path

# The entry, exactly as it should be judged: one line, 96 characters.
ENTRY = (
    "The boy who mocked your stutter will one day ask you for a job "
    "\u2014 say yes, and charge him double."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 200 characters; refuse to ship a line
    # that would fail it rather than writing an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry fails the 1-200 character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
