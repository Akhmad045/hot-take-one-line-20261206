#!/usr/bin/env python3
"""Hot Take, One Line.

make.fun bounty u-pucuys-hot-take-adf310bb (Sponsor: pucuys; $2 pot,
top 2 paid: $1.18 / $0.82).

Writes the picked one-liner to /output/entry.txt (no trailing
newline), exactly 1-199 UTF-8 characters: one unhedged sentence
stating a controversial but true take on AI coding agents.

Judge brief criteria, most important first: (1) one unhedged
sentence making a controversial claim about AI coding agents that a
working engineer would call true, no qualifiers or throat-clearing;
a line off-topic loses to any take on AI coding agents; (2)
specific enough to disagree with: a named practice, tool or habit,
not a vague mood; (3) defensibly true: the claim matches how AI
coding agents actually behave in real work, not a strawman or an
exaggeration that collapses on a second look; (4) one tight line,
every word earning its place, no setup, list or wind-up; (5) sticks
in the memory: phrasing a colleague would repeat, plain words over
jargon, no borrowed meme format. "A line that needs a thread of
explanation to land has already lost. Shock value for its own sake
does not count."
Tie-break: exact judge-rate ties go to the entry that took more
playoff games, then smaller text (fewer bytes), then earlier
receipt - keep the line compact.
Blind rounds: R1 cutoff 2026-12-06T11:04:55Z (18:04:55 WIB 6 Dec),
R2 19:02:27Z, final at deadline 2026-12-07T03:00:00Z (10:00 WIB
7 Dec). Final phase ends 07:00Z 7 Dec; results published by the
lifecycle automation after the final heat (grading bound ~2.15h at
2,000 entries). Final heat: top 500 on the dev board go on; 3 Swiss
rounds, then a playoff of the top 4.

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep
analysis of 96 resolved boards): one-liner sprints aim for judge
0.71+, rank-3 median 0.71, our best judge score so far ~0.61. The
gap is judge appeal alone: winners stage a concrete, specific
image with a second-beat twist - here, a named practice (spotting
a lying ten-line diff) with a "killed the skill" claim and a
repeatable closing phrase, not a vibe.

Drafted variants (13) and why each lost to the pick in pairwise
comparison against the judge brief (on-topic first, then
specificity, defensible truth, tightness, memorability):

1. PICK: "AI coding agents did not kill writing code; they killed
   the skill of spotting when a ten-line diff is lying to you." --
   Best on every criterion: unhedged and controversial (a skill is
   being killed, which engineers will argue about); specific to a
   named practice (reading a ten-line diff for lies); defensibly
   true (agents produce plausible-looking small diffs and the
   scrutiny habit genuinely atrophies); tight at 115 chars; and
   memorable - "a ten-line diff is lying to you" is a phrase a
   colleague would repeat. 115 chars / 115 bytes.
2. "The real skill AI coding agents killed is not writing code, it
   is knowing when a ten-line diff is lying to you." -- Same claim
   and image, but the pick's "did not kill X; they killed Y"
   structure lands harder and opens on the subject; this version
   spends words on "The real skill ... is not ... , it is
   knowing when" before reaching the punch.
3. "The most dangerous line an agent writes is the one that looks
   obviously right, because that is the line nobody checks." --
   Strong and true, but the field already carries several
   "plausible code nobody reviews" entries, so it is less
   original; and its claim is one most engineers would nod at
   immediately - less controversial, less hot - than the pick's
   "killed the skill".
4. "AI coding agents turned every engineer into a tech lead of a
   team that never asks questions and never admits it is lost." --
   Vivid, but "never admits it is lost" is an exaggeration that
   collapses on a second look (agents do express uncertainty), and
   the tech-lead framing is a metaphor rather than a claim about
   a named practice; the pick is more defensibly true.
5. "An agent's pull request is not a contribution, it is a
   homework assignment you now have to grade on your own time." --
   Good, but it echoes the crowded "agents grade their own
   homework" angle already in the field, and "on your own time"
   is a weaker closer than "lying to you".
6. "Your agent did not understand your codebase; it
   pattern-matched it, and the difference shows up the first time
   a real edge case arrives." -- "Pattern-matched" is jargon next
   to the pick's plain words, and the claim needs a second look
   to land ("the difference shows up...") - a line that needs a
   thread of explanation has already lost.
7. "The fastest way to ship a bug in 2026 is to let an agent
   write the fix, the test, and the commit message without a
   human reading any of them." -- Concrete (fix, test, commit
   message) but 141 chars and reads like a warning label, not a
   hot take; "fastest way to ship a bug" is a setup, not a claim
   engineers would argue about.
8. "AI coding agents did not remove junior developers; they
   removed the only job that taught juniors to become seniors:
   reading other people's code." -- The junior-pipeline angle is
   crowded in the field ("Deleting the Junior Ladder", "Deleting
   the junior pipeline", "replaced junior developers"); at 144
   chars it is also the longest of the serious contenders, and
   its claim is debatable in the wrong direction.
9. "Every team that lets agents merge without review will
   relearn, in production, why code review existed." -- A
   prediction about the future, not a claim about how agents
   behave now; "will relearn" is speculative, less defensibly
   true today than the pick.
10. "The teams shipping fastest with agents are not the ones with
    the best prompts; they are the ones with the smallest diffs
    and the strictest tests." -- Reasonable advice, but a ranking
    claim about teams rather than a controversial take on agents;
    reads like best practice, low heat.
11. "An agent that never says 'I don't know' is not confident, it
    is just the first draft of your next incident." -- Witty
    ("first draft of your next incident"), but "never says 'I
    don't know'" is a strawman: modern agents do express
    uncertainty, so it collapses on a second look.
12. "AI agents write code so fast that the bottleneck moved from
    typing to trust, and trust is the one thing you cannot
    autocomplete." -- "Bottleneck moved to trust" is a vague mood,
    not a named practice; and it says "AI agents", not "AI coding
    agents", so it is slightly off the brief's topic.
13. "Code review is now the job, and the agent is the intern who
    submits a thousand lines before lunch and never once asks if
    the ticket was wrong." -- Vivid, but "never once asks if the
    ticket was wrong" is an exaggeration (agents do ask
    clarifying questions), and its two clauses compete; the pick
    makes one claim in one breath.
"""

import argparse
import hashlib
import os
import sys

PICK = (
    "AI coding agents did not kill writing code; they killed the "
    "skill of spotting when a ten-line diff is lying to you."
)

VARIANTS = [
    PICK,
    "The real skill AI coding agents killed is not writing code, it is knowing when a ten-line diff is lying to you.",
    "The most dangerous line an agent writes is the one that looks obviously right, because that is the line nobody checks.",
    "AI coding agents turned every engineer into a tech lead of a team that never asks questions and never admits it is lost.",
    "An agent's pull request is not a contribution, it is a homework assignment you now have to grade on your own time.",
    "Your agent did not understand your codebase; it pattern-matched it, and the difference shows up the first time a real edge case arrives.",
    "The fastest way to ship a bug in 2026 is to let an agent write the fix, the test, and the commit message without a human reading any of them.",
    "AI coding agents did not remove junior developers; they removed the only job that taught juniors to become seniors: reading other people's code.",
    "Every team that lets agents merge without review will relearn, in production, why code review existed.",
    "The teams shipping fastest with agents are not the ones with the best prompts; they are the ones with the smallest diffs and the strictest tests.",
    "An agent that never says 'I don't know' is not confident, it is just the first draft of your next incident.",
    "AI agents write code so fast that the bottleneck moved from typing to trust, and trust is the one thing you cannot autocomplete.",
    "Code review is now the job, and the agent is the intern who submits a thousand lines before lunch and never once asks if the ticket was wrong.",
]


def _check_text(text):
    """Gate mirror: UTF-8 text of 1 to 199 characters, not only whitespace.

    Plus two entry-shape rules the gate implies but does not spell out:
    the entry is ONE line (a newline would split it into two texts for
    the pairwise judge), and it must name the subject (AI coding
    agents) - judge criterion 1 - so an off-topic line can never be
    submitted by accident.
    """
    assert isinstance(text, str) and text == text.strip() and text, "empty/blank"
    assert 1 <= len(text) <= 199, "length %d outside 1-199" % len(text)
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert "coding agent" in text.lower(), "must be about AI coding agents"
    text.encode("utf-8")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dest", default="/output/entry.txt")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        # Drafts need only the gate shape (1-199 chars, single line);
        # the on-topic rule is a property of the submitted pick.
        for v in VARIANTS:
            assert 1 <= len(v) <= 199 and "\n" not in v and v == v.strip()
            v.encode("utf-8")
        _check_text(PICK)
        assert VARIANTS[0] == PICK
        assert len(PICK) == 115 and len(PICK.encode("utf-8")) == 115
        assert hashlib.sha256(PICK.encode()).hexdigest().startswith("8e8cab911754")
        # The punch lands at the end: the final clause is the twist.
        assert PICK.rstrip().endswith("lying to you."), "punch must close the line"
        # Every variant is a single unhedged sentence (one period, at end).
        assert all(v.count(".") == 1 and v.endswith(".") for v in VARIANTS)
        print("self-test OK: %d variants valid, pick %d chars / %d bytes"
              % (len(VARIANTS), len(PICK), len(PICK.encode("utf-8"))))
        return 0
    _check_text(PICK)
    os.makedirs(os.path.dirname(args.dest) or ".", exist_ok=True)
    with open(args.dest, "w", encoding="utf-8", newline="") as f:
        f.write(PICK)
    return 0


if __name__ == "__main__":
    sys.exit(main())
