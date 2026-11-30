"""Candidate lines for 'Pets Complain: One Line, One Laugh'.

All candidates are original writing for this entry. Scored 0-5 against
each of the judge brief's five criteria (most important first):
  1. one-line complaint from a pet cat/dog, in the animal's voice
  2. laugh on the first read, an actual joke behind it
  3. sounds like a particular animal's day, small pet-life grievances
  4. one tight line, no setup, no filler
  5. fresh angle, not the usual lines about walks, dinner, the vacuum

Revision rounds (drafted, scored, revised — never copied from anywhere):
"""

CANDIDATES = [
    {
        "round": 1,
        "line": "I sit on your laptop to help and you move me like my contribution wasn't the whole meeting.",
        "scores": [5, 3, 4, 4, 2],
        "verdict": "REJECTED — laptop-cat is a known trope and the payoff "
                   "('wasn't the whole meeting') is soft; it reads as a cute "
                   "observation, not a joke that lands.",
    },
    {
        "round": 1,
        "line": "I knock one glass off the table and I'm 'destructive' — you drop your phone twice a day and nobody says a word.",
        "scores": [5, 4, 5, 4, 3],
        "verdict": "RUNNER-UP (21/25) — strong double-standard joke and very "
                   "cat, but knocking things off tables is the single most "
                   "cliched cat bit there is, so it loses on freshness, the "
                   "brief's fifth criterion.",
    },
    {
        "round": 2,
        "line": "You say 'who's a good boy' like it's a question, then you answer it yourself before I can.",
        "scores": [5, 3, 4, 4, 3],
        "verdict": "REJECTED — charming and dog-voiced, but there is no real "
                   "joke engine: the observation is the whole line and the "
                   "laugh never arrives.",
    },
    {
        "round": 2,
        "line": "You call my 3 a.m. zoomies a problem — I call it cardio, and frankly the audience loved it.",
        "scores": [5, 3, 4, 4, 2],
        "verdict": "REJECTED — 'zoomies' is a stock cat word and the cardio "
                   "reframe is a familiar shape; the laugh is a smirk, not "
                   "a landing.",
    },
    {
        "round": 3,
        "line": "You close the bathroom door like I haven't supervised every poop you've taken since 2019.",
        "scores": [5, 5, 5, 5, 4],
        "verdict": "PICKED (24/25) — the cat's most specific real grievance "
                   "(closed doors + bathroom supervision), addressed "
                   "straight at the human, with the payoff landing on the "
                   "last two words. Fresh: no walks, no dinner, no vacuum, "
                   "no knocked-over glass.",
    },
    {
        "round": 3,
        "line": "You bought a robot that feeds me at 6 a.m. sharp — I miss the days when guilt woke you up at 5.",
        "scores": [5, 4, 4, 3, 4],
        "verdict": "REJECTED (20/25) — good second beat ('guilt woke you up "
                   "at 5'), but the setup is long and the line needs the "
                   "reader to assemble the feeder first; the picked line "
                   "lands faster and tighter.",
    },
]

if __name__ == "__main__":
    for c in CANDIDATES:
        total = sum(c["scores"])
        print(f"round {c['round']}: {total}/25 — {c['line']}")
        print(f"    {c['verdict']}")
    best = max(CANDIDATES, key=lambda c: sum(c["scores"]))
    print(f"\nPICKED: {best['line']}")
    print(f"chars: {len(best['line'])} (gate: 1-140)")
