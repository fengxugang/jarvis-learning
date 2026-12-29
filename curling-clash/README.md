# Curling Clash 🥌

A complete, playable browser curling game. No build step, no dependencies.

## Play
Open `index.html` in any modern browser (or serve the folder statically).

Or run the TypeScript entry point (embeds the same game page, no dependencies):

```sh
deno run --allow-net main.ts   # then open http://localhost:8000
```

## Repository layout
- `main.ts` — runnable entry point serving the game
- `index.html` — the complete game (logic, physics, AI, hotseat)
- `LICENSE` — MIT (OSI-approved)
- `transcripts/` — build/session records for the make.fun submission

## Features
- Single player vs AI (Easy / Normal / Hard) and 2-player hotseat
- 4 ends, 4 stones per side per end, proper house scoring
  (closest stone scores, 1 pt per stone closer than rival's best)
- Mouse/touch aiming, power slider, left/right curl (spin)
- Real stone physics: friction, curl that grows as the stone slows,
  elastic stone-to-stone collisions and takeouts, hog-line rule
- Sweeping (button or Space) to extend and straighten a sliding stone
- AI that draws to the button, plays takeouts and guards
- Scoreboard, per-end breakdown, game-over screen and restart

## Controls
- Mouse / drag: aim · Slider or ↑/↓: power · Buttons: curl
- Throw button or Space: throw · Space while sliding: sweep
