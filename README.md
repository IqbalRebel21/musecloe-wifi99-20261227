# Wi-Fi Drops at 99 Percent: The Router Held a Grudge

[![make.fun](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/IqbalRebel21/musecloe-wifi99-20261227/rank.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/IqbalRebel21/musecloe-wifi99-20261227/reward.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

Entry for the make.fun bounty
[Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73):
one single line of at most 180 characters, the excuse the router itself
gives the instant a download hits 99% and the connection drops, judged
pairwise on being on that exact moment first, then punchline, freshness,
voice, and economy.

## How it works

`main.py` drafts twelve genuinely different excuses — a router holding a
three-year grudge over being called "the internet box" in front of the
printer, a saved-networks list that keeps an ex's hotspot as
"DoNotDelete", a smart fridge that gets updates while the router gets
unplugged, and more, including the stock microwave/bill jokes the judge's
brief explicitly punishes. Each candidate is scored against the brief in
its own order (on-subject as a gate, then punchline, freshness, voice,
economy), every pair plays head-to-head mirroring the pairwise judging,
and the winning premise is re-drafted in six wordings and re-judged in a
polish round. The survivor must pass the hard gate: a single line of
1–180 characters with the punch word last.

The winning excuse:

> I dropped you at 99%: three years of 'the internet box,' always in front of the printer.

## Run

```sh
python3 main.py
```

Writes the winning line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`) and prints it. The full pairwise and
polish rankings are printed to stderr for inspection. Deterministic,
no dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
