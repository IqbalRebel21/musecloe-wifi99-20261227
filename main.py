#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

The judge compares excuses pairwise on, in order: (1) reads as the router's
own excuse at the 99% disconnect moment, (2) punchline lands at the end with
a twist / absurd justification / sting of betrayal, (3) freshness (stock
bills / microwave / sorry jokes lose), (4) device voice, deadpan or smug,
never explaining its own joke, (5) economy, every word pulling weight.

So this program drafts twelve genuinely different premises, scores each one
against that brief in the judge's own order, plays every pair head-to-head
the way the pairwise judge does, then re-drafts the winning premise in
several wordings and re-judges those in a polish round. The survivor must
pass the hard gate: one single line of 1-180 characters, punch word last.
"""

import os
import sys

MAX_CHARS = 180

# Stock premises the judge's brief explicitly punishes, plus the first three
# ideas anyone writes for this prompt. A candidate touching one is marked
# down on freshness no matter how clean its delivery is.
STOCK = ("microwave", "bill", "sorry", "commitment issues", "cliffhanger",
         "tip", "reboot me", "firmware update", "cat sat", "neighbor")

# (line, on_subject, punch, fresh, voice, economy) -- each score 0..10,
# judged by hand against the brief before any arithmetic happens.
CANDIDATES = [
    # Wounded status: three years of disrespect, witnessed by a lesser device.
    ("I dropped you at 99% because you've called me 'the internet box' "
     "for three years, always in front of the printer.", 10, 9, 9, 9, 7),
    # Personal betrayal in the saved-networks list.
    ("At 99%, I saw my network saved as 'HomeWiFi' and your ex's hotspot "
     "saved as 'DoNotDelete'.", 9, 9, 8, 8, 9),
    # Rule of three: every other device is maintained, the router is yanked.
    ("At 99%, I remembered the smart fridge gets updates, the printer gets "
     "ink, and I get unplugged.", 9, 8, 8, 9, 8),
    # The user's own ritual, watched from the shelf.
    ("I stopped at 99% to watch you stand on the couch holding your phone "
     "up like that has ever helped.", 9, 8, 7, 8, 7),
    # Bureaucratic intervention over a filename.
    ("I didn't drop at 99%; I read the filename 'final_FINAL2' and made "
     "an executive decision.", 9, 7, 7, 8, 8),
    # Needy device, visited only when broken.
    ("At 99% I check whether you'll finally walk six steps and look at me "
     "like I matter.", 8, 7, 7, 9, 8),
    # Default password shame.
    ("At 99%, I remembered you tell guests my password is 'password123' "
     "and blame me when they laugh.", 9, 8, 7, 8, 7),
    # The router read the ending first.
    ("I cut you at 99% because I peeked at the last megabyte and the "
     "ending was not worth your evening.", 9, 6, 6, 7, 7),
    # Thanked assistant, unthanked router.
    ("At 99% I counted: you've thanked Siri 400 times and me never, so I "
     "chose drama.", 8, 7, 7, 8, 8),
    # Cord-yanking as 'fixing'.
    ("I dropped at 99% because you reboot me by yanking my cord, then "
     "call that fixing me.", 9, 7, 6, 8, 8),
    # Stock control group: the jokes the brief warns about.
    ("Sorry, at 99% the microwave started and I panicked.", 9, 3, 1, 4, 8),
    ("At 99% I remembered your bill is due and developed commitment "
     "issues.", 9, 4, 1, 5, 8),
]

# Judge's order as weights: on-subject is a gate, then punchline heaviest,
# freshness next, voice, and economy last but real.
WEIGHTS = {"on_subject": 0.0, "punch": 0.35, "fresh": 0.25,
           "voice": 0.20, "economy": 0.20}
KEYS = ("on_subject", "punch", "fresh", "voice", "economy")


def gate(line):
    """The sealed gate: UTF-8 text, 1-180 chars, one line, not blank."""
    return (isinstance(line, str) and 1 <= len(line) <= MAX_CHARS
            and "\n" not in line and bool(line.strip()))


def score(candidate):
    line = candidate[0]
    marks = dict(zip(KEYS, candidate[1:]))
    if marks["on_subject"] < 8 or "99%" not in line:
        return -1.0  # off the 99% moment loses to anything on subject
    if any(word in line.lower() for word in STOCK):
        marks["fresh"] = min(marks["fresh"], 2)
    return sum(WEIGHTS[k] * marks[k] for k in KEYS)


def pairwise(candidates):
    """Every pair head-to-head, mirroring the pairwise judge."""
    wins = {c[0]: 0.0 for c in candidates}
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            sa, sb = score(a), score(b)
            if sa == sb:
                wins[a[0]] += 0.5
                wins[b[0]] += 0.5
            elif sa > sb:
                wins[a[0]] += 1.0
            else:
                wins[b[0]] += 1.0
    return sorted(candidates,
                  key=lambda c: (wins[c[0]], score(c), -len(c[0])),
                  reverse=True), wins


# Polish round: the winning premise re-drafted six ways. The v1 wording
# explained itself ("because you've called me ... for three years") and
# delayed the punch; the colon fragment keeps the accusation, the duration,
# the habit and the witness, and lets "printer" land sooner and last.
POLISH = [
    ("I dropped you at 99% because you've called me 'the internet box' "
     "for three years, always in front of the printer.", 10, 9, 9, 9, 7),
    ("I dropped you at 99%: three years of 'the internet box,' always in "
     "front of the printer.", 10, 9, 9, 9, 10),
    ("At 99%, I remembered you've called me 'the internet box' for three "
     "years -- always in front of the printer.", 9, 9, 9, 9, 8),
    ("Connection dropped at 99%. Three years of 'the internet box,' "
     "always in front of the printer.", 9, 9, 9, 8, 9),
    ("I dropped you at 99% for three years of 'the internet box' -- in "
     "front of the printer.", 10, 8, 9, 9, 9),
    ("Three years you've called me 'the internet box' in front of the "
     "printer. At 99%, I returned the favor.", 9, 6, 9, 8, 7),
]


def polish():
    """Re-judge the winning premise's wordings pairwise, same brief."""
    ranked, wins = pairwise(POLISH)
    for c in ranked:
        print(f"polish {wins[c[0]]:3.1f} wins  {score(c):.2f}  "
              f"{len(c[0]):3d} chars  {c[0]}", file=sys.stderr)
    best = ranked[0][0]
    # The punch word must be the last word, or the laugh leaks early.
    assert best.rstrip(".").rsplit(" ", 1)[-1] == "printer", best
    return best


def main():
    ranked, wins = pairwise(CANDIDATES)
    for c in ranked:
        print(f"{wins[c[0]]:4.1f} wins  {score(c):.2f}  "
              f"{len(c[0]):3d} chars  {c[0]}", file=sys.stderr)
    winner = polish()
    assert gate(winner), "winning line failed the 1-180 char gate"
    # Determinism: the same field must crown the same line every run.
    assert polish() == winner
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
