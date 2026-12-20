**One listener has compared routes, blind, on 12 sounds.** Stable Audio 3 Medium won 10, procedural recipes won laser and fire, and Small SFX won none. That is one person's ear, not a general ranking.

## Where a sound can come from

| Route | Command | Needs | Licence question |
|---|---|---|---|
| Procedural | `synth` | nothing | none |
| ComfyUI | `gen` | a reachable server with Stable Audio 3 or Open | Stability Community License |
| Found or recorded | `library`, then `register` | the file and its terms | per file |
| Hosted APIs | outside the script | a key, payment, and your yes | per service |

Job by job, the current defaults are in [routes.md](https://github.com/m4bwav/sfxwright/blob/main/skills/sfxwright/references/routes.md). It also holds prompt advice and the musicwright line: anything with notes, key or tempo goes to musicwright.

The `gen` path has not been run against a server for this wiki. Installing a node, engine or large model, and any paid call, needs the user's yes.

## Synth recipes

`python sfx.py synth list` prints this table as JSON. Pass parameters with `--param name=value`. A value made only of digits, dots and a minus sign becomes a number; anything else stays text.

| Recipe | Parameters and defaults |
|---|---|
| `shaker` | `seconds` 0.6, `beans` 64, `res` 3200, `pole` 0.96, `shakes` 1, `sound_decay` 0.95, `system_decay` 0.999 |
| `modal` | `material` wood (glass, metal, plastic, stone, wood), `hardness` 0.6, `size` 1, `seconds`, `strike` (0-1, where it is hit; 0.1.23), `velocity` (0-1, harder is brighter; 0.1.23) |
| `footstep` | `surface` gravel (also wood, stone, metal, grass, snow), `weight` 0.6, `state` walk (also run, sneak) |
| `click` | `hz` 5000, `q` 12, `decay_ms` 20 |
| `switch` | `kind` plastic |
| `beep` | `hz` 800, `seconds` 0.12, `second_hz` |
| `wind` | `seconds` 8, `strength` 0.5, `gentle` |
| `fire` | `seconds` 6, `crackle` 9 |
| `explosion` | `seconds` 3.5, `distance` 0 (a number) |
| `whoosh` | `seconds` 0.8, `lo` 300, `hi` 4200, `q` 1.2, `passby` 0 (0.05-0.5 bends it like a passing source; 0.1.26) |
| `creak` | `seconds` 1.2, `hz` 420 |
| `retro` | `kind` coin (coin, laser, jump, hit, explode, powerup, blip, select, hurt, teleport) |
| `bubbles` | `seconds` 3, `size` 0.5, `jitter` 0.4, `rate` 12, `keep` 0.7 (0.1.12) |
| `rain` | `seconds` 6, `rate` 900, `surface` hard (hard, water, mixed), `bed` 0.15 (0.1.12) |
| `motor` | `seconds` 2.5, `rpm` 6000, `poles` 4, `spinup` 0.3, `spindown` 0.6, `brush` 0.05 (above 0.08 trips CLICK on purpose; 0.1.12) |
| `cricket` | `seconds` 4, `carrier` 4500, `pulses` 7, `period` 0.7, `pulse_rate` 58 (0.1.12) |
| `pluck` | `hz` 220, `t60` 0.8 (Karplus-Strong; 0.1.26) |
| `ir` | `seconds` 1.2, `decay` 2.2, `bright` 9000, `dark` 600 (a reverb impulse for `edit --op convolve --ir`; 0.1.28) |
| `shatter` | `material` glass (as `modal`), `size` 1 (0.3-3, bigger is lower and slower), `pieces` 12 (1-60; 1 is one object bouncing), `burst` 1 (0-1, the rupture noise; 0.7.0) |
| `swing` | `seconds` 0.45, `speed` 30 (m/s at the tip), `thickness` 0.008 (m, sets the whistle pitch), `length` 0.9 (m), `wake` 0.2 (0-1, the rush; 0.7.0) |
| `granular` | `seconds` 4, `grain_ms` 25 (5-60), `density` 80, `hz` 1800, `spread` 0.6, `q` 4, `colour` white |
| `sea` | `seconds` 30, `hs` 2 (wave height, m), `tp` 7.3 (peak period, s), `wind` 10 (m/s), `foam` 0.1 (0-1) |
| `gunshot` | `enclosure` 0.3 (0 open street, 1 small room), `distance` 0 (0-1), `pitch` 1 |
| `impact` | `size` 1 (0.3-2.5, bigger is deeper), `crack` 0.5 (0-1) |
| `rolling` | `material` wood (as `modal`), `speed` 0.5 (m/s, 0.05-3), `radius` 2 (cm, 0.3-10), `seconds` 2.5, `bumps` 0.3 (0-1; 0.8.0) |
| `scrape` | `material` metal (as `modal`), `speed` 0.5 (m/s), `roughness` 0.5, `pressure` 0.5, `seconds` 1.2 (0.8.0) |
| `squeal` | `kind` hinge (hinge, brake, chalk, glass), `speed` 0.3 (m/s, 0.02-1), `pressure` 0.5 (0-1), `seconds` 1.2 (0.10.0) |

Hear most of them in the [Sound gallery](Sound-Gallery). For layered sounds written as JSON, see [Synth patches](Synth-Patches).

## The same seed gives the same file

```text
$ python sfx.py synth modal --seed 7 --out a.wav; python sfx.py synth modal --seed 7 --out b.wav; python sfx.py synth modal --seed 8 --out c.wav; sha256sum a.wav b.wav c.wav
{"ok": true, "files": ["a.wav"]}
{"ok": true, "files": ["b.wav"]}
{"ok": true, "files": ["c.wav"]}
f175e917d824b63aff8d49ee767921f9c4fd9ecb2090618d47e8cbb3b386348f *a.wav
f175e917d824b63aff8d49ee767921f9c4fd9ecb2090618d47e8cbb3b386348f *b.wav
8fda7ad49f6def020c548bd966aa57901216505b29a405b8e666fa740f4ebb62 *c.wav
```

This was run on one machine and one Python. It is not promised across versions.

## Requested length is a maximum

The repository's learnings record a 3 second request to Stable Audio 3 Medium returning 1.6 seconds of sound and silence. Tidy generated takes and judge the `sound` reading, not the file length. Never ask a model for a walk cycle: make single steps, then `sequence`.
