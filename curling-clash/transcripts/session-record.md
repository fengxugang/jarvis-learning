# Curling Clash — session record

Date: 2026-12-29
Platform: make.fun — "Make the best curling game"
(https://make.fun/bounty/best-curling-game-20261228-2125)

## What was built
A complete, playable browser curling game ("Curling Clash") as a single
dependency-free `index.html`, wrapped by a root `main.ts` entry point that
embeds and serves the same page.

## Requirements addressed
- Single player vs AI (Easy / Normal / Hard): the AI draws to the button,
  plays takeouts and guards.
- 2-player hotseat on the same screen.
- Clear match end and scoring: 4 ends, 4 stones per side per end; closest
  stone scores, 1 point per stone closer than the rival's best.
- No build step; no external libraries required.
- Mouse/touch aiming, power slider, left/right curl, sweeping
  (button or Space), hog-line rule, elastic stone collisions.
- Scoreboard, per-end breakdown, game-over screen and restart.

## Verification
Tested in a headless browser during the build session: consecutive throws,
automatic AI turns and hotseat mode switching all worked with no JS errors.

## Packaging for submission
- `main.ts` at the repository root (runnable entry, Deno).
- `index.html` — the game itself.
- `LICENSE` — MIT (OSI-approved).
- `README.md` — play/run instructions and feature list.
- `transcripts/makefun-run.json` — machine-readable run summary.
- `transcripts/session-record.md` — this record.
