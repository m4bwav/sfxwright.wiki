# Synth patches

A patch is a JSON file in the `sfxwright-patch` format, version 1. `sfx.py patch` renders it to a WAV with the standard library only. The schema is [sfxwright-patch.schema.json](https://github.com/m4bwav/sfxwright/blob/main/skills/sfxwright/schema/sfxwright-patch.schema.json); the full reference is [patch.md](https://github.com/m4bwav/sfxwright/blob/main/skills/sfxwright/references/patch.md). New in 0.11.0.

## Commands

```text
sfx.py patch starters --out patches/                 # copy the six starters
sfx.py patch validate my.json                        # list errors; ok is false if any
sfx.py patch check my.json                           # ear-safety flags
sfx.py patch render my.json --out my.wav [--seed N] [--sr 48000]
sfx.py patch randomize my.json --seed 3 --amount 0.3 --out my_v3.json
```

## What a patch holds

| key | meaning |
|---|---|
| `format`, `version` | always `"sfxwright-patch"` and 1 |
| `name`, `description` | text; `name` also salts the noise seeds |
| `sr`, `seed` | sample rate (default 44100) and default seed (1) |
| `layers` | one or more; each renders alone, then they sum at their `start_s` |
| `lfos`, `mods` | named LFOs and a mod matrix that sends them to a layer's `pitch`, `amp`, `cutoff` or `pan` |
| `fx` | master effects: `distortion`, `bitcrush`, `delay`, `reverb` |
| `master` | `gain_db`, `peak_dbfs` (default -1), `fade_ms`, `normalize` |
| `ranges` | JSON Pointer to a number and its `[low, high]`, used by `randomize` |

A layer has a `source`: an oscillator (`osc`: sine, square, saw, triangle, pulse, with optional FM), `noise` (white, pink, brown), a `resonator`, or any synth `recipe` with its params. Each layer can add an envelope (`env`), a pitch glide (`pitch`), a filter (`filter`, lp, hp or bp, with a cutoff sweep) and its own `fx`.

Units sit in the key names: `_s` seconds, `_hz` hertz, `_db` decibels, `_cents`. Keys that start with `x-` are kept and ignored, so editors can store their own data. Any other unknown key is an error, so typos show up.

## Ear safety

`patch check` flags `LOUD_LONG_HIGH` (a bright layer held loud for a second or more), `RUNAWAY_FEEDBACK` (delay feedback 0.85 or more) and `LONG_UI` (a UI patch longer than 0.8 s). A flag means listen, not reject.

## The six starters

Each is rendered with `sfx.py patch render patches/<name>.json --seed 7`.

**UI click**: `sfx.py patch render patches/ui_click.json --seed 7`

https://github.com/user-attachments/assets/763b11a3-d9c6-4902-974d-4f4e9e2f04ff

**UI hover**: `sfx.py patch render patches/ui_hover.json --seed 7`

https://github.com/user-attachments/assets/b78a8c58-ac50-4e28-b447-6c07499e064e

**UI confirm**: `sfx.py patch render patches/ui_confirm.json --seed 7`

https://github.com/user-attachments/assets/af4dee1e-84a9-41c4-aa13-985c74df3b40

**Coin**: `sfx.py patch render patches/coin.json --seed 7`

https://github.com/user-attachments/assets/d3b0e072-f45e-4b07-91d1-777e21374dbf

**Whoosh**: `sfx.py patch render patches/whoosh.json --seed 7`

https://github.com/user-attachments/assets/9a76da1e-d480-45fc-b09e-bdd7dfcdef6b

**UI error** (`ui_error`): a low buzzy pulse pair. Its render at seed 7 trips the CUT_HEAD check, so it has no player yet.
