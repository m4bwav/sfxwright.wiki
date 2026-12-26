`sfx.py` has 40 commands. Most print one JSON object. `check`, `status` and `doc` print text unless asked otherwise.

## Exit codes

| Code | Means |
|---|---|
| 0 | The command ran. **This includes flags and a BLOCKED answer.** Read `flags` or `answer`; do not rely on the exit code to gate a build |
| 1 | `"ok": false`: a missing file, a refused edit, an invalid list, a failed `name --check` |
| 2 | Bad command line, from argparse: usage on stderr |

All output in the transcripts merges stdout and stderr.

## Plan

| Command | Flags |
|---|---|
| `init LIST` | `--project`, `--use {game,film,video,app,library,other}`, `--commercial {yes,no}` (all required), `--frame-rate`, `--style`, `--force` |
| `add LIST ID` | `--event`, `--kind {one-shot,loop,ambience,sequence,stinger,ui}`, `--length` (all required), `--variations` (1), `--route` (undecided), `--format` (wav), `--category`, `--brief`, `--layers`, `--loudness`, `--sync-point`, `--at`, `--trigger`, `--priority`, `--max-instances`, `--spatial {2D,3D}`, `--gain` (dB applied by `place`), `--sync-class {tight,loose,bed}`, `--role {hard,background,foley,design,ui}` |
| the same, for playback | `--pitch-range 0.9-1.1`, `--volume-range-db=-2-0`, `--no-repeat`, `--dist 0-30`, `--max-voices`, `--interval`, `--attack`, `--release`, `--mute-paused`. See [how a sound plays](Sound-List-Format#how-a-sound-plays) |
| `validate LIST`, `status LIST` | none |
| `plan` | `--axis name=count` (repeat), `--variations` (3), `--budget` |

`plan` compares three shapes before you commit to files:

```text
$ python sfx.py plan --axis surface=6 --axis force=3 --variations 4 --budget 100
{"ok": true, "axes": {"surface": 6, "force": 3}, "variations_each": 4, "full_product_files": 72, "shared_layers_files": 36, "shared_layers_means": "one layer set per axis value, combined at play time", "parameter_files": 24, "parameter_means": "record only surface; drive the other axes with pitch, filter or volume", "ask": ["Would a player notice if this axis were removed?", "Is it heard often enough to pay for itself?", "Can a parameter do it instead of a file?"]}
$ echo $?
0
```

## Make

| Command | Flags |
|---|---|
| `synth RECIPE` | `--out` (required: a `.wav` file for one take, or a folder), `--name`, `--takes` (1), `--seed` (1), `--sr` (44100), `--param name=value` (repeat), `--mp4 FILE` (waveform-playhead video, needs ffmpeg), `--rng python\|splitmix` (python), `--twice` (determinism check, writes nothing), `--range N` (expressive range over seeds 1..N with a samey flag, writes nothing). For `sea` also `--hs`, `--tp`, `--wind`, `--foam`, `--seconds` |
| `synth --ask WORDS` | finds the recipe and parameters for plain words; exit 2 when none fits |
| `synth list` | none; prints every recipe, its parameters and defaults, and the materials as JSON |
| `gen PROMPT` | `--seconds` (3), `--takes` (4), `--seed` (1), `--out` (takes), `--name` (take), `--model`, `--host`, `--timeout` (900), `--workflow-out`, `--from FILE` with `--change` (0 to 1): start from a sound instead of from noise |
| `patch ACTION [PATCH]` | `ACTION` is render, validate, check, randomize or starters; `--out`, `--seed`, `--amount` (0.3), `--sr`, `--mp4`. See [Synth patches](Synth-Patches) |
| `fit FILE` | writes a patch that imitates a recorded one-shot: `--out`, `--name`, `--render WAV`, `--quick`, `--floor` |
| `library FILES` | `--licence` (required), `--type {library,recording,generated,other}` (library), `--library`, `--title`, `--author`, `--url`, `--model`, `--prompt`, `--seed`, `--ai {yes,no}` (yes for `generated`, no for the rest) |
| `register LIST ID FILES` | none |

`gen` with no server fails with exit 1 and, given `--workflow-out`, writes the workflow. A run against a real server is not shown here: these transcripts point `SFX_COMFY_URLS` at a dead port.

```text
$ python sfx.py gen "heavy wooden crate dropped on concrete, dead room" --seconds 2 --takes 2 --out takes --name crate --workflow-out crate_workflow.json
{"ok": false, "error": "no reachable ComfyUI with an audio model", "fallback": "use `sfx.py synth` or a CC0 library, or run the workflow on any ComfyUI", "workflow": "crate_workflow.json"}
$ echo $?
1
```

The workflow asks for `stable_audio_3_small_sfx.safetensors` and adds the prompt wrapper `TrackType: SFX, ... Length: 2 seconds`.

`--timeout` counts from the moment the render starts, not from the moment it joins the queue (since 0.31.1).

`synth --ask` turns words into a recipe, and `fit` turns a recording into a patch you can vary:

```text
$ python sfx.py synth --ask "rain on a tin roof"
{"ok": true, "recipe": "rain", "params": {"surface": "hard"}, "matched": ["rain", "tin"]}
$ python sfx.py synth --ask "a dragon sneezing"
{"ok": false, "error": "no recipe fits these words; use gen or a library", "nearest": null, "exit": 2}
$ echo $?
2
$ python sfx.py fit hit.wav --quick --out hit.patch.json
{"ok": true, "patch": "hit.patch.json", "layers": ["noise"], "fit": {"band_db": 8.41, "env_r": 0.967, "score": 8.74}, "note": "a sketch, not a copy: listen beside the sample"}
```

## Check

| Command | Flags |
|---|---|
| `check [FILES]` | `--list`, `--id`, `--seconds`, `--loop`, `--waive FLAGS`, `--mono` (on by itself for `spatial: 3D` list sounds), `--noise` (look for a repeating noise buffer), `--key KEY` (look for a steady pitch off the music's key), `--tone-match`, `--json` |
| `set FILES` | `--force` (the set runs from soft to hard); at least two files |
| `timing FILE` | none |
| `find QUERY LIBRARY...` | ranks a library by how close each file sounds to `QUERY`: `--top` (10), `--segments` (also inside long recordings), `--segment-over` (2 s), `--segment-max` (4 s), `--env-weight` (1), `--flat`, `--max-files` (5000) |
| `voices LIST` | `--log calls.csv`, `--pool N` (both required), `--steal {oldest,newest}`, `--protect PRIORITY`: which sounds a full voice pool drops |
| `compare REF TEST` | how far a copy is from its reference, blind to phase: `--floor` (50), `--seconds` (30), `--model-floor FILE` |
| `mixtest` | `--hits`, `--bed`, `--out` (all required), `--snr` (-9,-3,3,9), `--count` (40), `--gap` (0.6), `--seed`: a mix whose hit times are known |
| `onsets FILE` | `--truth` (the file `mixtest` wrote), `--tol-ms` (30), `--merge-ms` (100), `--rise-db` (10) |
| `avsync` | `--video` (required), `--audio`, `--fps` (25), `--tol` (1 frame), `--max-lag` (0.5 s). Needs ffmpeg |
| `degrade IN OUT` | `--fault {click,dc,clip,cut-head,cut-tail,seam,noise,pad}` (required), `--amount`, `--at`, `--seed` |

Readings are explained on [Checks and flags](Checks-and-Flags).

`find` and `compare` read the sound itself, not the file name. `find` ignores level: the copy that is 12 dB quieter is as near as the original. `compare` does not: it reads the same copy as FAR, because every band is lower.

```text
$ python sfx.py find hit.wav s quiet.wav --top 2
{"ok": true, "query": "hit.wav", "query_print": {"seconds": 0.393, "centroid_hz": 236.9, "flatness": 0.0006}, "searched_files": 6, "searched_items": 6, "hits": [{"file": "s\\hit_01.wav", "start_s": 0.0, "end_s": 0.4, "distance": 0.0, "spectrum_db": 0.0, "envelope_db": 0.0, "seconds": 0.393, "centroid_hz": 236.9, "flatness": 0.0006}, {"file": "quiet.wav", "start_s": 0.0, "end_s": 0.4, "distance": 0.0, "spectrum_db": 0.0, "envelope_db": 0.0, "seconds": 0.393, "centroid_hz": 240.6, "flatness": 0.0018}], "skipped": [], "note": "ranked by measured likeness of spectrum and envelope, not by name or tags; listen before using, and each file's own licence still decides"}
$ python sfx.py compare s/hit_01.wav quiet.wav
{"ok": true, "ref": "s/hit_01.wav", "test": "quiet.wav", "flags": ["FAR"], "sr": 44100, "seconds": 0.4, "band_db": 10.0, "env_r": 0.989, "lts_db": 10.6, "level_db": -12.0}
```

## Edit

Every edit writes a new file and a new sidecar, and takes `--override-licence`.

| Command | Flags |
|---|---|
| `edit IN OUT` | `--op {tidy,trim,fade,gain,peak,pitch,stretch,reverse,convolve,dc,compress,softclip,highpass,lowpass,bell}` (required), `--value`, `--start`, `--end`, `--fade-in` (2 ms), `--fade-out` (20 ms) |
| `edit`, for one operation | compress: `--ratio` (6), `--knee`, `--makeup`. convolve: `--ir`, `--wet-db`. highpass, lowpass, bell: `--hz`, `--q`; the first two also `--stages` (1 to 4) |
| `layer FILES` | `--out` (required), `--gains`, `--offsets`, `--align {peak,start}`, `--recipe {bigger,pitch,offset}` |
| `vary FILES` | `--out` (required), `--name` (var), `--count` (6), `--pitch` (1), `--gain` (1.5), `--seed` |
| `sequence FILES` | `--out` (required), `--count` (8), `--gap` (0.55), `--jitter` (0.08), `--limp` (1.03: a factor from 0.5 to 2 for every second gap), `--gain` (2), `--breaks`, `--walkers` (1; 3 or more make a group bed), `--seed` |
| `loop IN OUT` | `--crossfade` (1), `--law {auto,power,gain}` (auto) |
| `level FILES` | `--out FOLDER` (required), `--target` (-18), `--strength` (0.75), `--ceiling` (-1), `--offset 'PATTERN=dB'`: one loudness for a set of sounds, by gain alone |
| `scene` | `--plan scene.json`, `--out` (both required), `--report`, `--sr` (48000), `--width` (0.7): moving sources in a room, from a plan, or [heard from a moving camera](#a-scene-heard-from-a-moving-camera) |
| `daw ACTION FILES` | `ACTION` is detect, export, open or bext; `--to {audacity,lmms,ardour,all}` (all), `--out`, `--gap` (0.5), `--description`: hands takes to an open-source editor |
| `place LIST` | `--out`, `--sr` (48000) |
| `tone IN` | `--out`, `--seconds`, `--min-seconds`, `--override-licence` |
| `pop IN` | `--out`, `--fps`, `--level`, `--verify`, `--tolerance` |
| `record-sheet LIST` | `--out`, `--all` |

`tone` finds a quiet stretch of a recording and can write a fill from it. `pop` adds or measures a 2 pop for sync. `record-sheet` writes a recording plan for sounds someone will record. `layer --recipe` stacks one file at several speeds or start points:

```text
$ python sfx.py tone bed.wav --out fill.wav --seconds 10
{"ok": true, "start_s": 4.9, "seconds": 3.1, "rms_db": -19.1, "flags": ["TONE_SHORT"], "bands_low_mid_high_db": [-43.9, -27.5, -33.4], "out": "fill.wav", "fill_seconds": 10.0}
$ python sfx.py layer hit.wav --out bigger.wav --recipe bigger --gains 0,-3,-6
{"ok": true, "out": "bigger.wav", "layer_peaks_db": {"hit.wav #0": -3.1, "hit.wav #1": -3.1, "hit.wav #2": -3.1}, "flags": ["END_SILENCE"], "warnings": ["ONSETS_COINCIDE: hit.wav #0 and hit.wav #1 start within 3 ms; stage them a few ms apart with --offsets", "ONSETS_COINCIDE: hit.wav #0 and hit.wav #2 start within 3 ms; stage them a few ms apart with --offsets", "ONSETS_COINCIDE: hit.wav #1 and hit.wav #2 start within 3 ms; stage them a few ms apart with --offsets"]}
$ python sfx.py record-sheet film.json --all
{"ok": true, "sounds": 1, "sheet": "# Recording sheet: p\n\nBefore the first take: stop the fridge, heating and fans, with your keys in the fridge so you restart it. Stand where the sound will be and listen. Clap, record and play back. Wear quiet clothes.\n\n48 kHz 24-bit; 96 kHz if it will be pitched far down. Watch peaks and leave at least 6 dB. Do not cut rumble now. Say the slate before each take. Vary each take: soft, hard, short, long. Record 30 s of the room with nobody moving.\n\n| Slate | Event | Layers | Length | Takes | Surface, material, distance | Done |\n|---|---|---|---|---|---|---|\n| door | slam | whole | 0.1 s | 3 |  |  |\n"}
```

The recipes are one engineer's ear each. In one blind listen of five sounds, `bigger` and generated parts each won once, the same as chance. Layering is an option, not a proven upgrade.

What each `edit` prints, on one synth creak:

```text
$ python sfx.py edit creak.wav e_tidy.wav --op tidy
{"ok": true, "out": "e_tidy.wav", "route": "tidy", "flags": []}
$ echo $?
0
$ python sfx.py edit creak.wav e_trim.wav --op trim --start 0.1 --end 0.5
{"ok": true, "out": "e_trim.wav", "route": "trim", "flags": ["CUT_HEAD", "CUT_TAIL"]}
$ echo $?
0
$ python sfx.py edit creak.wav e_pitch.wav --op pitch --value -5
{"ok": true, "out": "e_pitch.wav", "route": "varispeed", "flags": []}
$ echo $?
0
$ python sfx.py edit creak.wav e_stretch.wav --op stretch --value 1.5
{"ok": true, "out": "e_stretch.wav", "route": "stretch", "warning": "stretch on an impact smears the attack; prefer pitch (varispeed)", "flags": ["CUT_TAIL"]}
$ echo $?
0
```

`synth ir` makes a reverb impulse for `--op convolve` with no licence question. `--op compress` works in dB since 0.30.0: `--value` is the threshold (-6), `--ratio` the amount (6), `--knee` softens the corner and `--makeup` adds gain afterwards. Neither has been judged by ear:

```text
$ python sfx.py synth ir --out room_ir.wav
{"ok": true, "files": ["room_ir.wav"]}
$ python sfx.py edit creak.wav e_room.wav --op convolve --ir room_ir.wav
{"ok": true, "out": "e_room.wav", "route": "convolve", "flags": []}
$ python sfx.py edit creak.wav e_comp.wav --op compress --value -12 --ratio 4
{"ok": true, "out": "e_comp.wav", "route": "compress", "flags": []}
```

`--limp` is a factor. A value that only makes sense as a percentage is refused:

```text
$ python sfx.py sequence step.wav --out limp.wav --count 6 --limp 0.1
{"ok": false, "error": "--limp is a factor from 0.5 to 2: 1.1 makes every second gap 10 percent longer; got 0.1"}
$ echo $?
1
```

`level` brings a folder of one-shots to one loudness, and `scene` moves sources through a room:

```text
$ python sfx.py level hit.wav quiet.wav --out levelled
{"ok": true, "out": "levelled", "target_db": -18.0, "strength": 0.75, "files": [{"file": "hit.wav", "win_db": -17.32, "offset_db": 0.0, "gain_db": -0.51, "win_after_db": -17.83, "peak_after_db": -3.61, "limited_by": "target"}, {"file": "quiet.wav", "win_db": -29.32, "offset_db": 0.0, "gain_db": 8.49, "win_after_db": -20.83, "peak_after_db": -6.61, "limited_by": "target"}], "spread_before": {"range_db": 12.0, "p10_p90_db": 12.0}, "spread_after": {"range_db": 3.0, "p10_p90_db": 3.0}, "note": "loudness is the loudest 50 ms window RMS; strength below 1 keeps some designed softness. Listen to the set after."}
$ echo '{"duration": 3, "room": "moderate", "sources": [{"file": "creak.wav", "keys": [[0, -60, 0, 4], [3, 60, 0, 4]]}]}' > scene.json
$ python sfx.py scene --plan scene.json --out scene.wav
{"ok": true, "out": "scene.wav", "sr": 48000, "seconds": 3.5, "room": "moderate", "rt60_s": 0.5, "trim_db": 0.0, "mix": [{"t": 0.0, "lr_db": -1.98, "level_db": -31.74}, {"t": 0.5, "lr_db": -1.35, "level_db": -26.08}, {"t": 1.0, "lr_db": -0.44, "level_db": -24.27}, {"t": 1.5, "lr_db": 1.1, "level_db": -67.99}, {"t": 2.0, "lr_db": 0.39, "level_db": -127.73}, {"t": 2.5, "lr_db": 0.41, "level_db": -187.95}], "sources": [{"file": "creak.wav", "blocks": [{"t": 0.0, "lr_db": -13.66, "level_db": -38.44}, {"t": 0.5, "lr_db": -6.76, "level_db": -32.38}, {"t": 1.0, "lr_db": -3.87, "level_db": -32.63}, {"t": 1.5, "lr_db": null, "level_db": -240.0}, {"t": 2.0, "lr_db": null, "level_db": -240.0}, {"t": 2.5, "lr_db": null, "level_db": -240.0}]}], "events": [], "note": "lr_db above 0 is left; stereo cannot place front against back (az 0 and 180 both read centre). RT60 bands from arXiv:2610.34415"}
```

### A scene heard from a moving camera

Since 0.35.0 a plan can name the track of a camera or a head, one row per film frame: its place `px py pz`, its right axis `rx ry rz` and its forward axis `fx fy fz`. A sound with a `pos` or a `path` stays in the world. Here the camera turns 90 degrees to the right in three seconds and a sound straight ahead moves to the left (`az` above 0 is left):

```text
$ head -2 cam.csv
px,py,pz,rx,ry,rz,fx,fy,fz
0,0,1.7,1.0000,0.0000,0,-0.0000,1.0000,0
$ echo '{"duration": 3, "listener": {"file": "cam.csv", "fps": 24}, "sources": [{"file": "chirp_01.wav", "pos": [0, 6, 1.7], "loop": true}]}' > walk.json
$ python sfx.py scene --plan walk.json --out walk.wav
{"ok": true, "out": "walk.wav", ..., "blocks": [{"t": 0.0, "lr_db": 1.79, "level_db": -24.93, "az": 0.0, "dist_m": 6.0}, ..., {"t": 2.5, "lr_db": 38.44, "level_db": -24.93, "az": 75.0, "dist_m": 6.0}]}], ..., "listener": {"rows": 73, "fps": 24.0, "seconds": 3.042, "cuts_from": "track", "cuts": [], "top_speed_mps": 0.0}, "warnings": []}
```

Since 0.36.0 the track can also be the `camera.json` that [polywright](https://github.com/m4bwav/polywright/wiki) writes for a shot (`pw.py camplan`, `crowd` and `duel`): `"listener": "camera.json"`. Its frame rate and matrices are read as they are, so picture and sound share one camera.

A camera cut is found in the track and listed under `cuts`; the sound changes sides there within 10 ms. List cuts by row with `"cuts": [48, 96]` when one is missed, or give `[]` when there are none. The export for Blender and the names in other engines are in [plan.md](https://github.com/m4bwav/sfxwright/blob/main/skills/sfxwright/references/plan.md).

Since 0.1.25, `sequence --walkers 4` overlays four walkers, each with its own phase and pace, as one group footstep bed. Since 0.1.24, `check --mono` flags MONO_LOSS when summing the channels loses more than 3 dB:

```text
$ python sfx.py sequence step.wav --out group.wav --walkers 4 --count 6
{"ok": true, "out": "group.wav", "events": [0.0, 0.222, 0.441, 0.51, 0.577, 0.809, 0.959, 1.093, 1.143, 1.409, 1.491, 1.635, 1.682, 1.979, 2.093, 2.206, 2.211, 2.586, 2.694, 2.776, 2.779, 3.173, 3.24, 3.317], "seconds": 4.31}
$ python sfx.py check group.wav --mono
group.wav  4.311s sound 3.632s peak -1.0 rms -19.1 attack 285ms tail 1.37s floor -240 click 5.5  END_SILENCE
1 of 1 flagged; a flag means listen, not reject
```

## Finish and document

| Command | Flags |
|---|---|
| `finish IN OUT` | `--dest` (required), `--ceiling`, `--format`, `--sr`, `--bits {16,24}` (24), `--keep-ends` |
| `name` | `--check NAMES`, `--style {ucs,short}`, `--fx`, `--catid`, `--creator`, `--source`, `--user`, `--index` |
| `sheet FILES` | `--out` (required), `--width` (900): a waveform PNG |
| `review FILES` | `--out` (required), `--gap` (0.6), `--match`: one clip to listen to, with times |
| `review --blind` | `--pairs REAL,MADE ...`, `--out FOLDER`, `--seed`, `--no-match`: a blind A/B kit. `--score FOLDER --answers ABBA` counts the hits and gives the chance of guessing them |
| `doc LIST` | `--kind {cue,impl,credits}` (required), `--format {md,csv}`, `--out` |
| `ship LIST` | `--picked-only`, `--sell-as-pack` |
| `budget LIST` | none |
| `doctor` | `--host` |

```text
$ python sfx.py name --fx "Crate Drop Heavy" --catid WOODImpt --creator ME --source GAME
{"ok": true, "name": "WOODImpt_Crate Drop Heavy_ME_GAME", "warning": null}
$ echo $?
0
$ python sfx.py name --fx "Crate Drop Heavy" --style short
{"ok": true, "name": "crate_drop_heavy", "warning": null}
$ echo $?
0
$ python sfx.py review s/hit_0[1-3].wav --out review.wav --match
{"ok": true, "out": "review.wav", "index": [{"at_s": 0.0, "file": "hit_01.wav"}, {"at_s": 1.0, "file": "hit_02.wav"}, {"at_s": 2.0, "file": "hit_03.wav"}]}
$ echo $?
0
```

Destinations for `finish`, with the caveat that they are file-level peak references and not delivery specs:

| `--dest` | Peak ceiling | Rate | Format |
|---|---|---|---|
| game-sfx, unity | -3 dB | 48 kHz | wav |
| game-foley | -12 dB | 48 kHz | wav |
| game-ambience | -14 dB | 48 kHz | ogg |
| roblox | -3 dB | 48 kHz | ogg |
| film | -1 dB | 48 kHz | wav |
| web | -3 dB | 44.1 kHz | ogg |
| library | -1 dB | 96 kHz | wav |

`unity` is from the repository's finish reference and was not run; the others were.
