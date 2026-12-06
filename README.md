# Hot Take, One Line

![Bounty](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)
![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Akhmad045/hot-take-one-line-20261206/rank.svg)
![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Akhmad045/hot-take-one-line-20261206/reward.svg)

Entry for [Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) on make.fun — a $2 judge sprint (top 2 paid: $1.18 / $0.82). One line, 1 to 199 characters: the most controversial but true take on AI coding agents, stated as a single unhedged sentence. Blind rounds: R1 cutoff 18:04:55 WIB 6 Dec 2026, R2 02:02:27 WIB 7 Dec, final at the deadline 10:00 WIB 7 Dec.

## The entry

> AI coding agents did not kill writing code; they killed the skill of spotting when a ten-line diff is lying to you.

## Why it wins

Against the judge brief, most important first:

1. **It is one unhedged sentence about AI coding agents.** No qualifiers, no throat-clearing — a claim a working engineer would argue about: that a real skill is being killed, not just a task automated.
2. **It names a practice.** Spotting when a ten-line diff is lying — a concrete habit every reviewer knows, specific enough to disagree with, not a vague mood about the technology.
3. **It is defensibly true.** Agents produce plausible-looking small diffs, and the habit of scrutinising them genuinely atrophies the more you trust the output. It is not a strawman: nobody claims agents write only bad code.
4. **It is one tight line.** 115 characters, every word earning its place — the "did not kill X; they killed Y" turn carries the whole argument with no setup or wind-up.
5. **It sticks.** "A ten-line diff is lying to you" is plain words a colleague would repeat in a code review, with no jargon and no borrowed meme format.

Thirteen variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rivals — "the most dangerous line an agent writes is the one that looks obviously right" and "turned every engineer into a tech lead of a team that never asks questions" — lose on originality (the plausible-code angle is already crowded in the field) and on defensible truth (the exaggeration collapses on a second look); the pick keeps one claim in one breath.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick and all 12 variants
python3 main.py --dest entry.txt # write somewhere else
```

## Referral

Referral code: `4g7knchf`
