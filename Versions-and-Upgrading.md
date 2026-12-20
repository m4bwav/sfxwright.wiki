## 0.19.0, 2026-12-19

`synth --mp4` and `patch render --mp4` write an H.264+AAC video of the waveform with a playhead synced to the sound (avclip.py, shared with procwright and musicwright). `synth --rng splitmix` uses the same SplitMix64 generator as procwright, which game code can port; the default `python` RNG keeps every earlier take byte-identical. `synth --twice` checks a take renders identically twice; `synth --range N` reports the spread over seeds 1..N and flags samey recipes. `retro` gains `select`, `hurt` and `teleport`. `sounds.json` stays schema 1.

## 0.1.9 to 0.1.28, 2026-11-07 to 2026-11-18

New commands and options: `synth ir` and `edit --op compress` (0.1.28), `synth pluck` and `whoosh --param passby` (0.1.26), `sequence --walkers` (0.1.25), `check --mono` with MONO_LOSS and STEREO_3D, and the ONSETS_COINCIDE warning from `layer` (0.1.24), `modal` `strike` and `velocity` (0.1.23), and the `bubbles`, `rain`, `motor` and `cricket` recipes (0.1.12). Every new option defaults to the old behaviour. The other releases added reference notes only. `sounds.json` stays schema 1.

## 0.1.8, 2026-11-07

Adds `synth list`. The results of `plan` and the checks are unchanged since 0.1.5; 0.1.6 and 0.1.7 added reference notes only.

## 0.1.5, 2026-11-07

Since 0.1.0: `tone`, `pop`, `record-sheet`, `layer --recipe`, `add --gain` and the SEAM_SPECTRAL flag. Route defaults follow the blind listens. `finish` corrects a wrong extension. A wrong synth parameter names the parameter. `gen` survives a missed poll on a busy host. `sounds.json` stays schema 1. Full list: [CHANGELOG](https://github.com/m4bwav/sfxwright/blob/main/skills/sfxwright/CHANGELOG.md).

## 0.1.0, 2026-11-06

The first version: `sfx.py` (plan, synth, gen, checks, edits, finish, documents, ship), `sounds.json` schema 1, and the references. There is nothing to upgrade from.

No package registry applies. Update through the plugin:

```sh
claude plugin marketplace update sfxwright
claude plugin update sfxwright@sfxwright
```

Those two lines were not run for this wiki.

## What may change

- **Thresholds.** They are being calibrated, so the same file may flag differently in a later version. A change comes with a calibration note in the thresholds reference.
- **Route rankings.** They move with listening results.
- **`sounds.json`.** It changes only with a schema bump.
