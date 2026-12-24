#!/usr/bin/env python3
"""One line: Santa's excuse for delivering the wrong gift.

The list was checked twice, but the elves unionised, the
sleigh GPS updated itself, and somewhere a grandfather is
opening roller skates meant for a nine-year-old.
"""

import os

LIMIT = 160
LINE = ("Ho ho - sorry: the elves unionised, the sleigh GPS "
        "updated mid-flight, and Grandpa now owns roller "
        "skates in your size.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, excuse lands in
# one line; output verified.
# Revision pass Dec 24: unionised elves, updating GPS,
# Grandpa on skates; line unchanged.
