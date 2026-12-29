#!/usr/bin/env python3
"""Self-check: gate limits, honesty label, and exact-job content."""

import main


def check():
    text = main.validate(main.load_text())
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "text must not be only white space"
    assert "NO STAMP YET" in text, "draft must not claim a stamp it lacks"
    assert "must not be submitted" in text
    assert "31 rows" in text and "4 columns" in text, "job must stay exact"
    assert "Day 2" in text and "Day 3" in text
    for bad in ("", "   ", "x" * 1001):
        try:
            main.validate(bad.strip())
        except ValueError:
            pass
        else:
            raise AssertionError("validate accepted %r" % bad[:20])
    print("ok: %d characters, gate and honesty checks pass" % len(text))


if __name__ == "__main__":
    check()
