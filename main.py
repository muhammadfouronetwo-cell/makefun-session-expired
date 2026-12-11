# Session Expired v2 (11 Dec round-1 iteration, rank 3,426/4,065).
# Round-1 lesson: specific-loss entries beat our diffuse list of
# expiries. New premise: one concrete casualty - the 900-word
# 2 a.m. apology - logged out with the session, then a turn that
# makes the re-login itself the punchline. Timing over list.
import os
import sys

SETUP = "Your session has expired."
CASUALTY = "The 900-word apology you typed at 2 a.m. has been logged out too"
TURN = "please log in and mean it less this time"
MAX_CHARS = 199


def build():
    # Setup, casualty, turn: the order is the timing.
    text = SETUP + " " + CASUALTY + " \u2014 " + TURN + "."
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("length outside gate")
    if "\n" in text:
        raise ValueError("must stay on one line")
    for token in ("session has expired", "900-word apology", "mean it less"):
        if token not in text:
            raise ValueError("missing " + token)
    return text


def main():
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
