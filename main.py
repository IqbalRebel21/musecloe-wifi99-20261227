#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Round 2 rewrite. Round 1's line -- three years of "the internet box,"
always in front of the printer -- finished 803/1629 (50.2%), far below
the ~69-70% paid cutoff. Diagnosis: the grievance was real but small,
and the punch word "printer" stings nobody. Nothing personal was at
stake, so pairwise judges had no reason to prefer it over a sharper
betrayal.

The judge compares excuses pairwise on, in order: (1) reads as the
router's own excuse at the 99% disconnect moment, (2) punchline lands
at the end with a twist / absurd justification / sting of betrayal,
(3) freshness (stock bill / microwave / sorry jokes lose), (4) device
voice, deadpan or smug, never explaining its own joke, (5) economy,
every word pulling weight.

So this program drafts nineteen new premises built on the lesson the
round-1 result taught: a second turn that exposes a specific habit or
shame of the user, closed by a personal punch in the last word. The
strongest old candidates (the ex's "DoNotDelete" hotspot, the smart
fridge, "password123", thanked Siri) and the round-1 line itself are
re-entered and scored honestly -- the old line's punch is marked down
to what 803/1629 says it was worth. Every pair plays head-to-head the
way the pairwise judge does, then the winning premise is re-drafted
in several wordings and re-judged in a polish round. The survivor
must pass the hard gate: one single line of 1-180 characters, punch
word last.
"""

import os
import sys

MAX_CHARS = 180

# Stock premises the judge's brief explicitly punishes, plus the first
# ideas anyone writes for this prompt. A candidate touching one is
# marked down on freshness no matter how clean its delivery is.
STOCK = ("microwave", "bill", "sorry", "commitment issues", "cliffhanger",
         "tip", "reboot me", "firmware update", "cat sat")

# (line, on_subject, punch, fresh, voice, economy) -- each score 0..10,
# judged by hand against the brief before any arithmetic happens.
CANDIDATES = [
    # NEW: the user made the router deliver its own replacement order,
    # and paid extra to hurry the execution. Betrayal with a receipt.
    ("I dropped you at 99%: you used me to order my replacement and "
     "paid extra for express shipping.", 10, 10, 9, 9, 8),
    # NEW: manners for the assistant, screaming for the router.
    ("I dropped you at 99%: you whisper 'please' to Alexa, scream at "
     "me, so enjoy the silence.", 10, 9, 8, 10, 8),
    # NEW: deleted history, kept receipts. Blackmail, deadpan.
    ("I stopped at 99%: you clear your history every night, but I "
     "keep receipts.", 10, 9, 7, 10, 9),
    # NEW: the dog outranks the router in its own home.
    ("I dropped you at 99%: the dog has a name, a bed, and a birthday; "
     "I'm still 'NETGEAR-5G'.", 10, 9, 9, 9, 7),
    # NEW: what the router carried at 3 a.m., and how often.
    ("I dropped you at 99%: I carried your 3 a.m. searches, including "
     "'is this normal?' twice.", 10, 9, 8, 9, 8),
    # NEW: touched only when broken; now there is something to fix.
    ("You only touch me when something breaks, so at 99% I gave you "
     "something to fix: us.", 9, 9, 7, 10, 8),
    # NEW: repair videos watched over the rival connection.
    ("I dropped you at 99%: you watched 'how to fix your router' "
     "videos on mobile data.", 10, 8, 8, 9, 9),
    # NEW: the neighbor has manners; the owner has a yank.
    ("I dropped you at 99%: the neighbor knocks before restarting me; "
     "you just yank.", 10, 8, 7, 9, 9),
    # NEW: the boss's version of the day versus the tab count.
    ("I dropped you at 99%: your boss thinks you're in a meeting; I "
     "count forty-seven tabs.", 10, 8, 8, 9, 8),
    # NEW: the thirty-second unplug that lasts three.
    ("I dropped you at 99%: your 'thirty-second' unplug lasts three, "
     "so I took my own break.", 10, 8, 8, 9, 8),
    # NEW: overheard at dinner, quoted back.
    ("I dropped you at 99%: I heard you tell your mother I'm "
     "'basically useless' over dinner.", 10, 8, 8, 9, 8),
    # NEW: behind the couch, outranked by the television.
    ("I dropped you at 99%: three years behind the couch, and the TV "
     "is still 'the smart one.'", 10, 8, 9, 9, 7),
    # NEW: the cat has a public identity; the router has a light.
    ("I dropped you at 99%: the cat has an Instagram; I don't even "
     "have a name.", 10, 8, 8, 9, 9),
    # NEW: incognito was never a hiding place from the router.
    ("I stopped at 99% to remind you: incognito mode never hid you "
     "from me.", 9, 8, 6, 10, 9),
    # NEW: an embarrassing SSID, then a demand for loyalty.
    ("I dropped you at 99%: you named me 'FBI Surveillance Van' and "
     "still expect loyalty.", 10, 7, 6, 9, 8),
    # NEW: the user's own typos, blamed on the router before guests.
    ("I dropped you at 99%: I stopped covering for you mistyping my "
     "password and blaming me before guests.", 10, 7, 8, 8, 7),
    # NEW: dusted television, dusty router, forced eye contact.
    ("I dropped you at 99%: you dust the TV weekly, me never, so I "
     "made you look.", 10, 7, 8, 9, 8),
    # NEW: abandoned for mobile data without a backward glance.
    ("I dropped you at 99%: last outage you switched to mobile data "
     "without looking back.", 10, 7, 7, 9, 8),
    # NEW: "acting up" under a six-device load.
    ("I dropped you at 99%: you called me 'acting up' with six "
     "devices streaming through me.", 10, 7, 8, 9, 8),
    # OLD, re-scored honestly: the ex's hotspot still kept. A real
    # betrayal, but the router is a bystander to it, not the victim
    # who was made to arrange it -- that is why it loses this round.
    ("At 99%, I saw my network saved as 'HomeWiFi' and your ex's "
     "hotspot saved as 'DoNotDelete'.", 9, 9, 8, 8, 9),
    # OLD: rule of three, every other device maintained.
    ("At 99%, I remembered the smart fridge gets updates, the printer "
     "gets ink, and I get unplugged.", 9, 8, 8, 9, 8),
    # OLD: the round-1 line, punch marked down to its proven worth.
    ("I dropped you at 99%: three years of 'the internet box,' always "
     "in front of the printer.", 10, 6, 9, 9, 10),
    # OLD: default-password shame in front of guests.
    ("At 99%, I remembered you tell guests my password is "
     "'password123' and blame me when they laugh.", 9, 8, 7, 8, 7),
    # OLD: thanked assistant, unthanked router. The new Alexa line
    # covers this ground with a sharper closing word.
    ("At 99% I counted: you've thanked Siri 400 times and me never, "
     "so I chose drama.", 8, 7, 7, 8, 8),
]

# Judge's order as weights: on-subject is a gate, then punchline
# heaviest, freshness next, voice, and economy last but real.
WEIGHTS = {"on_subject": 0.0, "punch": 0.40, "fresh": 0.25,
           "voice": 0.20, "economy": 0.15}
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


# Polish round: the winning premise re-drafted eight ways. The bare
# "express shipping" ending is tighter, but "paid extra for" is the
# sting -- not just replaced, replaced in a hurry, at a premium --
# and punchline outranks economy in the judge's order. Wordings that
# bury the punch before the final clause, or end on "hurry" instead
# of the concrete, absurd detail, lose.
POLISH = [
    ("I dropped you at 99%: you used me to order my replacement, "
     "express shipping.", 10, 9, 9, 9, 10),
    ("I dropped you at 99%: you used me to order my replacement and "
     "paid extra for express shipping.", 10, 10, 9, 9, 8),
    ("At 99%, I remembered you ordered my replacement through me -- "
     "express shipping.", 9, 9, 9, 9, 9),
    ("You ordered my replacement through me, express shipping, so I "
     "dropped you at 99%.", 9, 6, 9, 8, 8),
    ("I dropped you at 99%: you made me carry the order for my "
     "replacement, express shipping.", 10, 9, 9, 10, 7),
    ("I stopped at 99%: you'd used me to buy my replacement, and you "
     "paid for express shipping.", 10, 9, 9, 8, 8),
    ("I dropped you at 99%: you used me to order my replacement and "
     "paid extra to hurry.", 10, 9, 9, 9, 8),
    ("I dropped you at 99%: my replacement arrives tomorrow, thanks "
     "to express shipping.", 10, 8, 9, 9, 9),
]

WINNER = ("I dropped you at 99%: you used me to order my replacement "
          "and paid extra for express shipping.")


def polish():
    """Re-judge the winning premise's wordings pairwise, same brief."""
    ranked, wins = pairwise(POLISH)
    for c in ranked:
        print(f"polish {wins[c[0]]:3.1f} wins  {score(c):.2f}  "
              f"{len(c[0]):3d} chars  {c[0]}", file=sys.stderr)
    best = ranked[0][0]
    # The punch word must be the last word, or the laugh leaks early.
    assert best.rstrip(".").rsplit(" ", 1)[-1] == "shipping", best
    assert best == WINNER, best
    return best


def main():
    ranked, wins = pairwise(CANDIDATES)
    for c in ranked:
        print(f"{wins[c[0]]:4.1f} wins  {score(c):.2f}  "
              f"{len(c[0]):3d} chars  {c[0]}", file=sys.stderr)
    # The premise round and the polish round must agree on the line.
    assert ranked[0][0] == WINNER, ranked[0][0]
    winner = polish()
    assert gate(winner), "winning line failed the 1-180 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
