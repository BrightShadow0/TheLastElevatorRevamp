# The Last Elevator (revamp)

A painted 2.5D browser build of The Last Elevator. The live page is one
self-contained file; this repo holds that file plus the source it is built from.

Live: https://brightshadow0.github.io/TheLastElevatorRevamp/
(index.html is served straight from the repo root by GitHub Pages, branch main.)

## Files

| file | what it is |
| --- | --- |
| `index.html` | the shipped build. One file, all art inlined. Do not edit by hand. |
| `game.html` | the game itself: canvas drawing, state machine, input. Loads plates from `assets/` when run directly. |
| `build.py` | builds `index.html` from `game.html` + `deploy_assets/`. |
| `deploy_assets/` | the nine painted plates, already compressed to their shipped size. |

## Rebuild

```
python3 build.py            # writes ./index.html
python3 build.py out.html   # or write it somewhere else
```

Requires Python 3 and nothing else. The build is deterministic: the bytes in
`deploy_assets/` are the bytes that go into `index.html`, so a rebuild of a
given commit reproduces that commit's `index.html` exactly.

To publish, replace `index.html` in the repo root with the rebuilt file and let
Pages pick it up. Keep the filename `index.html`.

## Running the game source directly

`game.html` loads `assets/` (the full-size plates), so it only runs in place:

```
python3 -m http.server 8000    # from the repo root, then open /game.html
```

## Debug flags

`game.html` and `index.html` both honour these query parameters, used for
capturing stills:

- `?still=1&s=open|turn|shut|dead|win` - jump straight to a state.
- `?still=1&t=1.7` - step the simulation to 1.7s and draw that frame.
- `?still=1&t=1.7&ff=1` - same, plus a state/door HUD strip along the top. The
  strip only appears with both flags; normal play never draws it.
- `?still=1&s=open&b=0|1|2` - pick which visitor body is in the doorway.

## Art

`deploy_assets/` holds the shipped plates at shipped size: background
1440x810 JPEG q78, door leaf 800x1200 JPEG q78, panel 290x780 PNG 64 colours,
visitor bodies 240px wide PNG 96 colours, face plates 170px wide PNG 64
colours. The full-size plates under `assets/` are the working originals and are
not committed; the compressed set is what the build consumes.

## Timing

The loop runs to constants reverse-engineered from the shipped 0.26.2 bundle,
all in `T` near the top of `game.html`:

- doors open 1.95s eased; on a single-visitor stop 1.02s after a 250ms hold
- doors close 1.45s, quadratic on a single-visitor stop, linear otherwise,
  after a 380ms press-to-move beat
- visitor walks: human 2.8s, mimic 3.35s, boilerman 1.5s, tall 3.2s, pursuer 4s
- visitors start 6.45 deep; rescued cap 15; start floor 50; exit floor 1
- single-visitor encounter starts 0.8s after arrival
