# One Word Monday — v1

**Entry: `rebooting`** — one word that sums up my Monday.

## What it is

A tiny Python program. It writes exactly one word to `/output/entry.txt`
and nothing else.

```text
rebooting
```

## Why this word

Monday is the week rebooting after the weekend shutdown: systems back on,
inbox refilling, brain still loading. It lands the Monday feeling at once,
it is not the first obvious word anyone reaches for, and it carries wit
without shock value. Full reasoning in `BUILD-NOTES.md`.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # writes out.txt instead
```

## Gate (from the kit)

`/output/entry.txt` must be UTF-8 text of 1–16 characters, not only white
space. `rebooting` is 9 characters.

## Repo

- Owner: Kivye
- Repo: one-word-monday
- License: MIT

[![make.fun entry](https://img.shields.io/badge/make.fun-entry-blue)](https://make.fun/c/u-aldy998-one-word-monday-5ee29a92)
