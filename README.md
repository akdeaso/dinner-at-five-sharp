# Dinner at Five Sharp

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/akdeaso/dinner-at-five-sharp/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/akdeaso/dinner-at-five-sharp/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Entry for the make.fun bounty
[The Cat's One-Line Resignation Letter](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28).

## The line

> I resign effective Friday: Mrs. Alvarez in 4B offered dinner at five sharp; you served mine at 5:07 Tuesday and called me dramatic.

23 words, 131 characters, inside the competition gate of at most 25 words
and 1-200 characters.

## Why it works

The first half is a real resignation memo, not a joke setup: an effective
date (Friday) and a competing offer already on the table from a named
neighbor in a numbered unit (Mrs. Alvarez in 4B). The cat is not begging or
threatening; it holds the leverage, and the human is the one being left.

The second half is the evidence, timed to the minute. Dinner at five sharp
against dinner at 5:07 on Tuesday is a seven-minute grievance treated as a
breach of contract, which is exactly how a cat experiences feeding time.
The final word, "dramatic," is the sting: the human's own dismissal of the
complaint becomes the reason the resignation is final.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cat-resignation-out python3 main.py
cat /tmp/cat-resignation-out/entry.txt
```

## How it works

`main.py` keeps the line as two constants, `NOTICE` (the formal resignation
and the outside offer) and `GRIEVANCE` (the timed complaint and the sting),
joins them in `render()`, and validates the combined string before writing:
length within the 1-200 character gate, at most 25 words, a single line, no
tabs, plain ASCII, no leading or trailing whitespace, and no double spaces.
The file is written atomically via a temporary file in the same directory
followed by a rename, so a reader never sees a half-written entry.
