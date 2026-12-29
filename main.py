#!/usr/bin/env python3
"""Local composer for the Strangers Build Log entry.

Honesty rule: this program never invents a stamped build log. The real
entry text is the `the_build` text returned by runbynobody.com after each
day of the strangers build, pasted verbatim into build_log.txt in this
repository. Until that real, signed deal exists, build_log.txt holds a
clearly labelled local draft: the exact day-1 job prepared for a stranger,
the two parts offered in return, and the day-2/day-3 reply slots. The
composer validates the gate (UTF-8, 1..1000 characters, not only white
space) and writes the text to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 1000
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "build_log.txt")


def load_text(path=SOURCE):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def validate(text):
    if not text.strip():
        raise ValueError("entry text is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters; gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    return text


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(HERE, "output", "entry.txt")


def main():
    text = validate(load_text())
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
