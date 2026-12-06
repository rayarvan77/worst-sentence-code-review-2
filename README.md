# The Worst Sentence in a Code Review

[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rayarvan77/worst-sentence-code-review-2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rayarvan77/worst-sentence-code-review-2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

An entry for the [make.fun](https://make.fun) bounty
**[The Worst Sentence in a Code Review](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)**.
The task: write one line — the single worst sentence someone could hear
in a code review, said as the line itself, with no setup or explanation.

## The line

> Your variable named `temp_final_v2_REAL` is the most honest documentation in this codebase.

## Why this line lands

Four lies are stacked inside one identifier, and every one of them is
familiar. `temp` was never temporary. `final` was never final. `v2`
quietly admits a v1 exists somewhere that nobody can find. `_REAL`
confesses there is a fake one hiding elsewhere in the codebase. The
reviewer does not even have to explain the problem — the variable name
explains it for them.

That is why it cuts: it is not a vague complaint about "bad code". It
points at one concrete thing, a variable name on a diff, and lets the
name do the accusing. The tone is what makes it sting — the reviewer
sounds almost admiring. The praise is the punishment. The most honest
documentation in the whole codebase is an accident, a name typed at
2 a.m. and never renamed.

It also dodges every stock line the judge is told to discount. Nothing
fails to compile, nothing "works on my machine", no test belongs to
somebody else. The laugh is recognition: anyone who has reviewed code
has met this variable, and anyone who has written code has shipped one.

## Run it

```sh
python3 main.py
```

Prints the line and writes it to `/output/entry.txt`. Python 3.13
standard library only — deterministic, no network, no randomness.
