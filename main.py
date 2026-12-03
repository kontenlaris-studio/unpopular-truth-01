"""One Sentence, One Unpopular Truth.

A single brutally honest sentence about everyday life: the five-minute
break that never ends. The truth is one everyone quietly agrees with —
nobody's break is ever five minutes — and the sting is in the final
clause, where the screen time report, the one witness that never lies
and never forgets, knows exactly how long the break has really been
running. The runner-up
was the inbox line (4,213 unread emails, deleting them like burning a
library never visited), but it is 39 characters longer and its metaphor
is literary where this one is a scene everyone has lived: the break that
started three hours ago and is, technically, still going.
"""

import os

ENTRY = "The \"5-minute break\" you took three hours ago is still running, and your screen time report knows it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
