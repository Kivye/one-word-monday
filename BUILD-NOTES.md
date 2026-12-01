# BUILD-NOTES.md — One Word Monday v1 ("rebooting")

## Kit (fresh, verified this session)

- Slug: `u-aldy998-one-word-monday-5ee29a92`
- Kit tarball: `kitdl/kit.tar.gz`
  - sha256: `da459832e9194d63de7a3ef3926c35ae764e774495fec202b07cf6158fde65ef`
  - size: 16,922,187 bytes
  - bundle_sha256 (manifest): `a4a9045ec00631d1267810621b061e0ee50464bc8266d08ad3a004066dc19979`
  - All 8 manifest files hash-verified OK (RULES.txt, cli/makefun.mjs,
    cli/site.json, competition.yaml, harness files).
- Kit init anchor (this session, before first write to main.py):
  `makefun anchor da935939b2024c39055e5175b8da6bebd9967ec0 round 34419118`
- requires_tool / env_secrets: `env_secrets: false` (competition.yaml).
  No tool/env secret needed. Harness: program/v1, runtimes node22 +
  python3.13. Entry program is Python 3 (`main.py`).

## Gate (kit RULES, verbatim substance)

- `/output/entry.txt` = UTF-8 text, 1–16 characters, not only white space.
  Valid → 1, else 0 and no judging.
- Judge: house judge (z-ai/glm-5.3-flash, superbot, reasoning high),
  pairwise, no ties, margin 1–5, both orders per game.
- Judge criteria, in order: (1) single word/emoji about Monday;
  (2) lands a Monday feeling a reader recognises at once; (3) fresh, not
  the first obvious word; (4) wit or warmth, more than a flat label;
  (5) works on its own, no explanation. Shock value does not count.
- Blind rounds: R1 cutoff 2026-12-01T00:20:00Z (1 Des 07:20 WIB).
  Final heat: top 500 dev board; prizes 1st $1.18, 2nd $0.82 (total $2).
- 3 fixed house texts (anchors) + 3 rungs are sealed; an entry
  byte-identical to one takes no prize. "rebooting" is not an obvious
  anchor candidate (vs tired / Monday / ugh / coffee), but this cannot be
  verified from the kit — accepted residual risk, recorded here.
- Board is BLIND: no opponent texts visible, so no AMATI.md against top
  entries is possible in this round (recorded honestly, not skipped).

## Candidates (ATM+ draft, ≥4)

1. `rebooting` — the week restarts after the weekend shutdown.
2. `snoozed` — the alarm got snoozed; Monday morning in one word.
3. `undead` — zombie Monday; witty but leans on shock/gimmick.
4. `respawn` — gamer term: respawning into the week; niche audience.
5. `unready` — honest Monday feeling, but a flat label, no wit.
6. `Mondaying` — verbing Monday; clever, but contains the obvious word
   "Monday" itself (criterion 3 penalty).
7. `groundhog` — Groundhog Day repetition; needs the film reference
   worked out (criterion 2 weak: reader must work it out).

## Mock-judge (pairwise, reasoning-based, self-critique)

- External bench model: NOT RUN — no bench relay key available in this
  builder session. This is a reasoning-based pairwise self-critique
  against the judge's published criteria, recorded honestly as NOT RUN
  per the mock-judge gate (fallback, not a pass claim).
- `rebooting` vs `snoozed`: rebooting wins (~margin 3). Both single words;
  rebooting lands the whole-Monday restart feeling, snoozed only the
  alarm moment; rebooting wittier.
- `rebooting` vs `undead`: rebooting wins (~margin 2). Undead borders
  shock value; rebooting warmer and more Monday-specific.
- `rebooting` vs `respawn`: rebooting wins (~margin 3). Respawn is gamer
  niche; rebooting recognised at once by everyone.
- `rebooting` vs `unready`: rebooting wins (~margin 4). Unready is a
  flat label, fails criterion 4 (wit/warmth).
- `rebooting` vs `Mondaying`: rebooting wins (~margin 2). Mondaying
  carries the first-obvious word "Monday" (criterion 3 penalty).
- `rebooting` vs `groundhog`: rebooting wins (~margin 3). Groundhog
  needs inference; rebooting lands instantly.
- Winner: **`rebooting`** — 6/6 pairwise wins in self-critique.

## Build (this session, by this builder)

- Pass 1: `main.py` written with rehearsal constant `WORD = "snoozed"`.
- Pass 2 (edit round): `WORD = "rebooting"` + rationale comment.
- Pass 3 (edit round): self-gate assert (1–16 chars, not whitespace-only).
- No staged code was read or copied: main.py written fresh from the
  kit gate + the chosen word. Kit SDK files not used (no vendor/ needed).

## Verification (by code, this session)

- Ran `main.py` 3×: 2× with override output path, 1× default
  `/output/entry.txt`.
- All 3 outputs byte-identical: `rebooting`, 9 bytes / 9 chars.
- sha256 (all three): `60fc9d814de454ca096fe2dc3f37e326b7f81b83dac32668aeae48a893ceebfa`
- Gate check by code: 1 ≤ 9 ≤ 16 → True; not only whitespace → True.
- `entry.txt` staged in `artifacts/v1/` = the default-path output.

## Status

- STAGED, NOT SUBMITTED. Fire via cron `makefun-aldy-one-word-r1-fire`
  at 1 Des 2026 06:50 WIB (30 min before R1 cutoff 07:20 WIB).
- Session (builder) id: `6ab508d6-8053-4fd8-b222-3bd93d4bfa3e`.
