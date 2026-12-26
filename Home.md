sfxwright is a skill for AI coding agents, plus a standard-library Python script (`sfx.py`), for planning, making, editing, checking and documenting sound effects. It keeps each file's source and licence beside it. It is not a sound library, a model or an audio editor, and it cannot hear.

Version 0.36.1. It is an agent plugin on GitHub, with no package on any registry.

## Hear it

Six sounds from `sfx.py synth`, made with no model and no download. Each video is the sound over its waveform; press play with audio on.

**Explosion**: `sfx.py synth explosion --seed 7`

https://github.com/user-attachments/assets/9ecb75c1-f352-4a9d-9ca8-bded81207c9e

**Fire**: `sfx.py synth fire --seed 7 --seconds 6`

https://github.com/user-attachments/assets/d89a4ef6-7261-49fe-b058-dccefbd0f320

**Sea** with 2 m waves and a 12 m/s wind: `sfx.py synth sea --seed 7 --seconds 8 --hs 2 --wind 12`

https://github.com/user-attachments/assets/1cdb04cc-8629-49a1-9cb4-1fab7fa85b9e

**Retro blip**: `sfx.py synth retro --seed 7`

https://github.com/user-attachments/assets/c51cd269-a096-4267-ac35-2d3d9ed02bc8

**Breaking glass**: `sfx.py synth shatter --seed 7`

https://github.com/user-attachments/assets/6815a08c-d43f-4d00-b6c2-4913c407ccb9

**Sword swing**: `sfx.py synth swing --seed 7 --param thickness=0.006`

https://github.com/user-attachments/assets/263b5810-6a0b-4f37-b746-a3a611a958fa

More, with the patch starters, in the [Sound gallery](Sound-Gallery).

## Read this first

- Little of this has been heard. One person compared three routes, blind, on twelve sounds. A few recipes passed or failed a first listen. The rest is checked by numbers only, and the pages say which is which.
- **A flag means listen.** It is not a verdict, and a clean result does not mean a sound is good.
- **`set` does not catch pitch-shifted copies.** Six `vary` copies of one footstep pass it clean. See [Checks and flags](Checks-and-Flags#what-set-misses).
- **Thresholds are being calibrated.** Treat every limit as provisional.
- **`ship` keeps a record.** It is not legal advice.

## The smallest example

Six footsteps, a set check, a walk and a timing check, with no model and no download:

```text
$ python sfx.py synth footstep --param surface=gravel --takes 6 --out takes --name step
{"ok": true, "files": ["takes\\step_01.wav", "takes\\step_02.wav", "takes\\step_03.wav", "takes\\step_04.wav", "takes\\step_05.wav", "takes\\step_06.wav"]}
$ python sfx.py set takes/step_*.wav
{"ok": true, "files": 6, "flags": [], "near_duplicates": [], "outliers": [], "peak_spread_db": 0.0, "rms_spread_db": 1.78, "corr_max": 0.316, "corr_median": 0.163, "attack_dist_median": 0.26, "note": "heuristic; a blind listen decides whether a set machine-guns"}
$ echo $?
0
$ python sfx.py sequence takes/step_*.wav --out walk.wav --count 12
{"ok": true, "out": "walk.wav", "events": [0.0, 0.577, 1.143, 1.682, 2.206, 2.779, 3.324, 3.839, 4.363, 4.946, 5.533, 6.078], "seconds": 7.05}
$ python sfx.py timing walk.wav
{"ok": true, "onsets": 11, "mean_gap_s": 0.55, "gap_cv": 0.045, "neighbour_corr_median": 0.162, "flags": []}
$ echo $?
0
```

Every transcript in this wiki is real output from `sfx.py` 0.32.0 (the camera example in Commands: 0.35.0), run on Windows with Python 3.14 and no reachable ComfyUI. Windows prints `\\` in JSON paths; Linux and macOS print `/`. Those two systems run the test suite in CI, but these transcripts were not run on them.

## Pages

- [Getting started](Getting-Started): install, what needs ffmpeg or ComfyUI, the first run.
- [Commands](Commands): every command and flag, with exit codes.
- [Command list](Command-List): every command of `sfx.py` 0.36.1 with its options, from the tool's own help.
- [Sound list format](Sound-List-Format): `sounds.json` and the sidecars, the contract with other plugins.
- [Checks and flags](Checks-and-Flags): what each flag reads, and what the checks miss.
- [Routes and synth recipes](Routes-and-Synth-Recipes): where sounds come from, recipe parameters, how far to trust each.
- [Rights and shipping](Rights-and-Shipping): licences, what edits refuse, BLOCKED, CHECK and CLEAR.
- [Workflows](Workflows): a variation set, a loop, a film cue, a shipping pass.
- [Errors and edge cases](Errors-and-Edge-Cases): exact messages and surprises.
- [FAQ](FAQ): short answers.
- [Works with](Works-With): the plugins it pairs with and why.
- [Versions and upgrading](Versions-and-Upgrading): what has been released.
- [Development](Development): tests, size budget, the release rule.

Elsewhere: [README](https://github.com/m4bwav/sfxwright#readme), [changelog](https://github.com/m4bwav/sfxwright/blob/main/skills/sfxwright/CHANGELOG.md), [issues](https://github.com/m4bwav/sfxwright/issues).
