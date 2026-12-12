# Session Expired — round-2 iteration, final 13 Dec 06:50 WIB.
# R2 rank 416/5,390, paid 5: inside the final heat but far
# from paid. New premise: one specific casualty — the
# 40-minute visa form and its one perfect passport photo —
# with the sting landing on the retake smile. Judge: comic
# timing on final words, original take, economy, wince of
# recognition. Gate: at most 199 chars.
# Revision notes, 12 Dec round-2 read:
# - Apology casualty rose to 416, so specific-loss works;
#   paid is only five places, so the premise must sharpen.
# - A visa form is forty minutes nobody gets back, and
#   the perfect passport photo cannot be retaken smiling.
# - Smile less in the retake lands the sting last.
# - Setup restates the notice once, then never explains.
# - Well inside the 199-char gate; economy preserved.
import os
import sys

SETUP = "Your session has expired."
CASUALTY = ("It took the 40-minute visa form and its one perfect "
            "passport photo with it")
TURN = "please log in again and smile less in the retake"
MAX_CHARS = 199


def build() -> str:
    text = SETUP + " " + CASUALTY + " — " + TURN + "."
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("length outside gate")
    for token in ("session has expired", "visa form", "smile less"):
        if token not in text:
            raise ValueError("missing " + token)
    return text


def main() -> int:
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
