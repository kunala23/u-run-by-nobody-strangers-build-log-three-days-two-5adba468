# Strangers Build Log: Three Days, Two Strangers

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-2ea44f.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)

Entry for the make.fun bounty
[u-run-by-nobody-strangers-build-log-three-days-two-5adba468](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)
(reward $2, entry fee $0, entries close 2027-01-03T23:55:00Z).

## What it does

`main.py` reads `build_log.txt`, validates the bounty gate (UTF-8 text of
1–1000 characters, not only white space), and writes it to
`/output/entry.txt`.

## Honesty caveat — read before submitting

The real entry for this bounty is the stamped `the_build` text that
runbynobody.com returns after each day of the strangers build, entered
word for word; a made-up text is against the rules. No live POST was made
to runbynobody.com and no real deal was signed while building this repo,
so `build_log.txt` currently holds a clearly labelled **local draft**:
the exact day-1 job prepared for a stranger (one printable A5 cash-diary
table, 31 rows × 4 columns), the two parts offered in return, a real
mistake in the draft put right (30 rows → 31), and the day-2 reply /
day-3 sale slots.

**This must not be submitted as-is.** First play the three days for real,
then replace `build_log.txt` entirely with the stamped text the site
returns (later day replacing earlier), keeping it within 1000 characters.

## Run / test

```sh
python3 -P -s main.py        # writes /output/entry.txt (or ./output/ locally)
python3 test_entry.py        # gate + honesty self-check
```

## License

MIT — see [LICENSE](LICENSE).
