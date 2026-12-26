## 0.36.1, 2026-12-25

The `listener` of `scene` can be the `camera.json` that polywright writes for a shot. See [Commands](Commands#a-scene-heard-from-a-moving-camera). A file with missing frames, or with matrices written column by column, is refused (0.36.0 took both).

## 0.35.0, 2026-12-25

`scene` can be heard from a moving camera: a `listener` track, with sounds that stay at a `pos` or on a `path` in the world. See [Commands](Commands#a-scene-heard-from-a-moving-camera). `synth footstep` gains `surface=leaves`, and `foot=paw` with `claws`. Nobody has listened to either yet, and the paw has no recording to compare with.

Old scene plans sound the same, but some are refused now: `doppler` or `loop` with a word such as `"no"` (it counted as yes), true or false as a number, more than 240 dB of gain, `active` that ends before it starts, and a `send_db` word in a room without reverb. `pos`, `path` and `listener` were ignored before and have a meaning now. `scene --out` stops instead of writing over an input or a file it did not make. `synth footstep` stops at an unknown `state` or a `weight` outside 0 to 2.

## 0.34.0, 2026-12-24

`gen --from FILE` starts Stable Audio 3 from a sound instead of from noise; `--change` 0 to 1 sets how far it moves away. Nobody has listened to it yet.

## 0.33.0 to 0.33.3, 2026-12-22 and 2026-12-23

`synth droid` makes wordless robot babble and computer tones. `voices` replays a game's play calls against a voice pool and lists what each sound loses. ffmpeg no longer reads the caller's input (0.33.2), so a `while read` loop keeps all its file names. `synth --ask` gives a named thing its own sound when a robot's sound word stands before it (0.33.3).

## 0.32.0, 2026-12-22

`library --type generated` counts as AI-made; it used to need `--ai yes` as well. If you recorded generated files without it, record them again and run `register`. A generated file without `--model` makes `ship` answer CHECK. New licence names for openly licensed models, LTX, HunyuanVideo-Foley and Mirelo. `sequence --limp` accepts 0.5 to 2 only: scripts that passed another value stop with an error. `sounds.json` stays schema 1.

## 0.31.0 and 0.31.1, 2026-12-21 and 2026-12-22

`scene` scatters one-shots by category with `events`. `gen --timeout` counts from the start of the render, not from joining the queue, so a busy ComfyUI no longer ends the wait. A render that made no file is an error now; it used to be `ok` with an empty list.

## 0.30.0, 2026-12-20

`edit --op compress` was rebuilt and works in dB, so the same settings sound different from earlier versions. New `--knee` and `--makeup`. `scene` gains `doppler`, off by default.

## 0.20.0 to 0.29.0, 2026-12-19 and 2026-12-20

Reference pages for the sound chips of the NES, Game Boy, SNES, Genesis, C64, Apple II, PC speaker, AdLib, Sound Blaster and Amiga. No command changed.

## 0.19.0, 2026-12-19

`synth --mp4` and `patch render --mp4` write an H.264+AAC video of the waveform with a playhead synced to the sound (avclip.py, shared with procwright and musicwright). `synth --rng splitmix` uses the same SplitMix64 generator as procwright, which game code can port; the default `python` RNG keeps every earlier take byte-identical. `synth --twice` checks a take renders identically twice; `synth --range N` reports the spread over seeds 1..N and flags samey recipes. `retro` gains `select`, `hurt` and `teleport`. `sounds.json` stays schema 1.

## 0.2.0 to 0.18.0, 2026-11-19 to 2026-12-18

New commands: `avsync` (0.2.1), `scene` (0.2.2), `compare` (0.2.4), `level` (0.9.0), `patch` (0.11.0), `fit` and `daw` (0.12.0), `onsets`, `mixtest` and `review --blind` (0.13.0), `find` (0.16.0). New recipes: `sea`, `gunshot`, `impact`, `shatter`, `swing`, `rolling`, `scrape`, `squeal`, `riser`, `downlifter`, `subdrop`, `drum`, `cloth`, `roomtone`, `chop`, `engine` and `jet`. `add` takes playback rules (0.2.3).

Two defaults changed what you hear. `fire` has crackles of more uneven size since 0.4.0. `loop` measures how alike the two ends are and picks the crossfade law since 0.17.0; `--law power` is the old one.

## 0.1.9 to 0.1.29, 2026-11-07 to 2026-11-18

New commands and options: `synth granular` (0.1.29), `synth ir` and `edit --op compress` (0.1.28), `synth pluck` and `whoosh --param passby` (0.1.26), `sequence --walkers` (0.1.25), `check --mono` with MONO_LOSS and STEREO_3D, and the ONSETS_COINCIDE warning from `layer` (0.1.24), `modal` `strike` and `velocity` (0.1.23), and the `bubbles`, `rain`, `motor` and `cricket` recipes (0.1.12). Every new option defaults to the old behaviour. The other releases added reference notes only. `sounds.json` stays schema 1.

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
