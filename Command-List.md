<!-- wikiwright commands: written from the tool's own help. Run the command again instead of editing. -->

Every command of `sfx.py` 0.36.1, printed from the tool's own help.

| command | what it does |
|---|---|
| [`doctor`](#doctor) | what is installed and reachable, and which routes that allows |
| [`init`](#init) | start a project's sounds.json |
| [`add`](#add) | add a sound to the list |
| [`validate`](#validate) | check the list against the format |
| [`status`](#status) | one line per sound |
| [`plan`](#plan) | variation matrix: axes to file counts, with cheaper shapes side by side |
| [`synth`](#synth) | render a procedural recipe |
| [`patch`](#patch) | render, validate, check or randomize a synth patch (JSON); starters copies examples |
| [`fit`](#fit) | fit a synth patch to a recorded sound, so it can be varied and rendered again |
| [`daw`](#daw) | find Audacity, LMMS or Ardour; export takes as their project files; embed bext provenance |
| [`gen`](#gen) | render through a reachable ComfyUI, from words or (--from) from a sound |
| [`library`](#library) | record the source and licence of a found or recorded file |
| [`register`](#register) | attach files and their provenance to a sound in the list |
| [`check`](#check) | per-file readings and flags |
| [`tone`](#tone) | the steadiest quiet stretch of a recording, and a fill made from it |
| [`pop`](#pop) | add a 2-pop at head and tail (one frame of 1 kHz, 2 s clear of the programme), or verify one |
| [`set`](#set) | one variation set: duplicates, outliers, level |
| [`timing`](#timing) | a sequence: are the hits too evenly spaced or too alike |
| [`find`](#find) | search a library by sound: files, or takes inside long files, ranked by likeness to a query |
| [`compare`](#compare) | a reference against its re-encoded or re-synthesized copy: band error over time, envelope, spectrum |
| [`onsets`](#onsets) | onset times; --truth scores recall per SNR band |
| [`mixtest`](#mixtest) | a mix with known placements to try onsets on: mix.wav and truth.json |
| [`degrade`](#degrade) | plant a known fault, to test the checks |
| [`edit`](#edit) | trim, fade, gain, pitch, stretch, reverse, convolve, dc, tidy, softclip, highpass, lowpass, bell |
| [`layer`](#layer) | stack parts with offsets, aligned on their peaks |
| [`vary`](#vary) | a variation set from one or more sources |
| [`sequence`](#sequence) | place single hits into a walk or run with uneven timing |
| [`loop`](#loop) | make a seamless loop and score the seam |
| [`record-sheet`](#record-sheet) | a recording plan for the sounds someone will record |
| [`avsync`](#avsync) | sound against picture: audio onsets vs video motion, lag and match rate (needs ffmpeg) |
| [`scene`](#scene) | move sources through a room by a plan, or hear them from a camera track: pan, distance, reverb send (stereo) |
| [`place`](#place) | lay sounds on a timeline by their sync points and report frame errors |
| [`finish`](#finish) | level and format per destination |
| [`level`](#level) | level a set to one loudness: partial pull to a target, peak-safe, per-file offsets |
| [`name`](#name) | build or test a file name |
| [`sheet`](#sheet) | waveform PNG for looking |
| [`review`](#review) | one clip to listen to, with times |
| [`doc`](#doc) | cue sheet, implementation sheet or credits, from the list |
| [`ship`](#ship) | can this project ship these sounds? |
| [`budget`](#budget) | disk and memory estimate per category |
| [`voices`](#voices) | replay a game's log of play calls against a voice pool: which sounds it drops, how many voices are enough |

## doctor

What is installed and reachable, and which routes that allows

<details><summary>Usage and options</summary>

```text
usage: sfx.py doctor [-h] [--host HOST]

what is installed and reachable, and which routes that allows

options:
  -h, --help   show this help message and exit
  --host HOST
```

</details>

## init

Start a project's sounds.json

<details><summary>Usage and options</summary>

```text
usage: sfx.py init [-h] --project PROJECT --use {game,film,video,app,library,other}
                   --commercial {yes,no} [--frame-rate FRAME_RATE] [--style STYLE] [--force]
                   list

start a project's sounds.json

positional arguments:
  list

options:
  -h, --help            show this help message and exit
  --project PROJECT
  --use {game,film,video,app,library,other}
  --commercial {yes,no}
  --frame-rate FRAME_RATE
  --style STYLE
  --force
```

</details>

## add

Add a sound to the list

<details><summary>Usage and options</summary>

```text
usage: sfx.py add [-h] --event EVENT --kind {one-shot,loop,ambience,sequence,stinger,ui}
                  --length LENGTH [--variations VARIATIONS] [--route ROUTE] [--format FORMAT]
                  [--category CATEGORY] [--brief BRIEF] [--layers LAYERS] [--loudness LOUDNESS]
                  [--sync-point SYNC_POINT] [--at AT] [--trigger TRIGGER] [--priority PRIORITY]
                  [--max-instances MAX_INSTANCES] [--spatial {2D,3D}] [--gain GAIN]
                  [--sync-class {tight,loose,bed}] [--role {hard,background,foley,design,ui}]
                  [--pitch-range PITCH_RANGE] [--volume-range-db VOLUME_RANGE_DB] [--no-repeat]
                  [--dist DIST] [--max-voices MAX_VOICES] [--interval INTERVAL] [--attack ATTACK]
                  [--release RELEASE] [--mute-paused]
                  list id

add a sound to the list

positional arguments:
  list
  id

options:
  -h, --help            show this help message and exit
  --event EVENT
  --kind {one-shot,loop,ambience,sequence,stinger,ui}
  --length LENGTH
  --variations VARIATIONS
  --route ROUTE
  --format FORMAT
  --category CATEGORY
  --brief BRIEF
  --layers LAYERS       comma-separated roles: transient,body,tail
  --loudness LOUDNESS
  --sync-point SYNC_POINT
  --at AT
  --trigger TRIGGER
  --priority PRIORITY
  --max-instances MAX_INSTANCES
  --spatial {2D,3D}
  --gain GAIN           dB applied by place
  --sync-class {tight,loose,bed}
  --role {hard,background,foley,design,ui}
  --pitch-range PITCH_RANGE
                        per-play pitch ratio low-high, e.g. 0.9-1.1
  --volume-range-db VOLUME_RANGE_DB
                        per-play gain dB low-high, write --volume-range-db=-2-0 (a leading minus
                        needs =)
  --no-repeat           never play the same take twice in a row
  --dist DIST           3D min-max distance in engine units, e.g. 0-30
  --max-voices MAX_VOICES
                        voice cap for the event
  --interval INTERVAL   sustainer replay interval s low-high, e.g. 0.2-0.7
  --attack ATTACK       fade in seconds
  --release RELEASE     fade out seconds
  --mute-paused
```

</details>

## validate

Check the list against the format

<details><summary>Usage and options</summary>

```text
usage: sfx.py validate [-h] list

check the list against the format

positional arguments:
  list

options:
  -h, --help  show this help message and exit
```

</details>

## status

One line per sound

<details><summary>Usage and options</summary>

```text
usage: sfx.py status [-h] list

one line per sound

positional arguments:
  list

options:
  -h, --help  show this help message and exit
```

</details>

## plan

Variation matrix: axes to file counts, with cheaper shapes side by side

<details><summary>Usage and options</summary>

```text
usage: sfx.py plan [-h] [--axis AXIS] [--variations VARIATIONS] [--budget BUDGET]

variation matrix: axes to file counts, with cheaper shapes side by side

options:
  -h, --help            show this help message and exit
  --axis AXIS           name=count, repeat per axis
  --variations VARIATIONS
  --budget BUDGET
```

</details>

## synth

Render a procedural recipe

<details><summary>Usage and options</summary>

```text
usage: sfx.py synth [-h] [--ask ASK] [--out OUT] [--name NAME] [--takes TAKES] [--seed SEED]
                    [--sr SR] [--param PARAM] [--mp4 MP4] [--rng {python,splitmix}] [--twice]
                    [--range N] [--hs HS] [--tp TP] [--wind WIND] [--foam FOAM]
                    [--seconds SECONDS]
                    [recipe]

render a procedural recipe

positional arguments:
  recipe

options:
  -h, --help            show this help message and exit
  --ask ASK             plain words; prints the recipe and params that fit, or ok false and exit 2
                        (then use gen)
  --out OUT             a .wav file for one take, or a folder
  --name NAME
  --takes TAKES
  --seed SEED
  --sr SR
  --param PARAM         name=value for the recipe
  --mp4 MP4             also write an H.264+AAC MP4: the waveform with a playhead synced to the
                        sound (needs ffmpeg)
  --rng {python,splitmix}
                        python (default) or splitmix: portable SplitMix64, same as procwright
  --twice               render twice and check the takes are identical; writes nothing
  --range N             expressive range over seeds 1..N; writes nothing
  --hs HS               sea: significant wave height m
  --tp TP               sea: peak period s
  --wind WIND           sea: wind U10 m/s
  --foam FOAM           sea: whitecap cover 0..1
  --seconds SECONDS     length s
```

</details>

## patch

Render, validate, check or randomize a synth patch (JSON); starters copies examples

<details><summary>Usage and options</summary>

```text
usage: sfx.py patch [-h] [--out OUT] [--seed SEED] [--amount AMOUNT] [--sr SR] [--mp4 MP4]
                    {render,validate,check,randomize,starters} [patch]

render, validate, check or randomize a synth patch (JSON); starters copies examples

positional arguments:
  {render,validate,check,randomize,starters}
  patch

options:
  -h, --help            show this help message and exit
  --out OUT
  --seed SEED
  --amount AMOUNT       randomize: 0..1 of the way to a random point in each range
  --sr SR
  --mp4 MP4             render: also write a waveform-playhead MP4 (needs ffmpeg)
```

</details>

## fit

Fit a synth patch to a recorded sound, so it can be varied and rendered again

<details><summary>Usage and options</summary>

```text
usage: sfx.py fit [-h] [--out OUT] [--name NAME] [--render RENDER] [--quick] [--floor]
                  [--override-licence]
                  file

fit a synth patch to a recorded sound, so it can be varied and rendered again

positional arguments:
  file

options:
  -h, --help          show this help message and exit
  --out OUT
  --name NAME
  --render RENDER     also render the fitted patch to this WAV
  --quick             one layer, no refinement
  --floor             render seeds 11 and 12, report their distance as the floor and the excess
                      above it
  --override-licence  edit despite a no-derivatives licence; say why to the user
```

</details>

## daw

Find Audacity, LMMS or Ardour; export takes as their project files; embed bext provenance

<details><summary>Usage and options</summary>

```text
usage: sfx.py daw [-h] [--to {audacity,lmms,ardour,all}] [--out OUT] [--gap GAP]
                  [--description DESCRIPTION]
                  {detect,export,open,bext} [files ...]

find Audacity, LMMS or Ardour; export takes as their project files; embed bext provenance

positional arguments:
  {detect,export,open,bext}
  files

options:
  -h, --help            show this help message and exit
  --to {audacity,lmms,ardour,all}
  --out OUT
  --gap GAP
  --description DESCRIPTION
```

</details>

## gen

Render through a reachable ComfyUI, from words or (--from) from a sound

<details><summary>Usage and options</summary>

```text
usage: sfx.py gen [-h] [--from FILE] [--change CHANGE] [--seconds SECONDS] [--takes TAKES]
                  [--seed SEED] [--out OUT] [--name NAME] [--model MODEL] [--host HOST]
                  [--timeout TIMEOUT] [--workflow-out WORKFLOW_OUT] [--override-licence]
                  [prompt]

render through a reachable ComfyUI, from words or (--from) from a sound

positional arguments:
  prompt                with --from it may be left out: the source's own prompt is used

options:
  -h, --help            show this help message and exit
  --from FILE           start from this sound: variations of a take, or a drawn or mouthed sketch
                        that gives timing and pitch curve
  --change CHANGE       with --from: 0.3 close to the source, 0.5 (default), 0.7 loose; above 0.8
                        little of it is left
  --seconds SECONDS     default 3, or the source's length
  --takes TAKES
  --seed SEED
  --out OUT
  --name NAME
  --model MODEL         part of a checkpoint name
  --host HOST
  --timeout TIMEOUT
  --workflow-out WORKFLOW_OUT
                        write the workflow here when no host can run it
  --override-licence    edit despite a no-derivatives licence; say why to the user
```

</details>

## library

Record the source and licence of a found or recorded file

<details><summary>Usage and options</summary>

```text
usage: sfx.py library [-h] --licence LICENCE [--type {library,recording,generated,other}]
                      [--library LIBRARY] [--title TITLE] [--author AUTHOR] [--url URL]
                      [--ai {yes,no}] [--model MODEL] [--prompt PROMPT] [--seed SEED]
                      files [files ...]

record the source and licence of a found or recorded file

positional arguments:
  files

options:
  -h, --help            show this help message and exit
  --licence LICENCE
  --type {library,recording,generated,other}
  --library LIBRARY
  --title TITLE
  --author AUTHOR
  --url URL
  --ai {yes,no}         default: yes for --type generated, no for the rest
  --model MODEL         model or service that made the file
  --prompt PROMPT
  --seed SEED
```

</details>

## register

Attach files and their provenance to a sound in the list

<details><summary>Usage and options</summary>

```text
usage: sfx.py register [-h] list id files [files ...]

attach files and their provenance to a sound in the list

positional arguments:
  list
  id
  files

options:
  -h, --help  show this help message and exit
```

</details>

## check

Per-file readings and flags

<details><summary>Usage and options</summary>

```text
usage: sfx.py check [-h] [--list LIST] [--id ID] [--seconds SECONDS] [--loop] [--waive WAIVE]
                    [--mono] [--tone-match TONE_MATCH] [--noise] [--key KEY] [--json]
                    [files ...]

per-file readings and flags

positional arguments:
  files

options:
  -h, --help            show this help message and exit
  --list LIST
  --id ID
  --seconds SECONDS     expected sound length
  --loop
  --waive WAIVE         comma-separated flags this brief allows, such as CLICK for crackle
  --mono                fold to mono and flag a loss over 3 dB; on by default for 3D sounds in a
                        list
  --tone-match TONE_MATCH
                        a neighbouring recording: flag a fill whose bands do not match it
  --noise               noise-based sound: flag a repeating noise buffer (NOISE_PERIOD)
  --key KEY             the music's key ('A minor', 'Eb major', 'E minor pentatonic') or notes
                        'A,C,E': flag a steady pitch off it (OFF_KEY)
  --json
```

</details>

## tone

The steadiest quiet stretch of a recording, and a fill made from it

<details><summary>Usage and options</summary>

```text
usage: sfx.py tone [-h] [--out OUT] [--seconds SECONDS] [--min-seconds MIN_SECONDS]
                   [--override-licence]
                   input

the steadiest quiet stretch of a recording, and a fill made from it

positional arguments:
  input

options:
  -h, --help            show this help message and exit
  --out OUT             write a fill made from the stretch
  --seconds SECONDS     fill length; a short stretch is crossfaded to reach it
  --min-seconds MIN_SECONDS
                        flag a shorter stretch
  --override-licence
```

</details>

## pop

Add a 2-pop at head and tail (one frame of 1 kHz, 2 s clear of the programme), or verify one

<details><summary>Usage and options</summary>

```text
usage: sfx.py pop [-h] [--out OUT] [--fps FPS] [--level LEVEL] [--verify] [--tolerance TOLERANCE]
                  input

add a 2-pop at head and tail (one frame of 1 kHz, 2 s clear of the programme), or verify one

positional arguments:
  input

options:
  -h, --help            show this help message and exit
  --out OUT
  --fps FPS
  --level LEVEL         pop level in dBFS
  --verify              measure existing pops, frames off the 2 s mark
  --tolerance TOLERANCE
                        frames
```

</details>

## set

One variation set: duplicates, outliers, level

<details><summary>Usage and options</summary>

```text
usage: sfx.py set [-h] [--force] files [files ...]

one variation set: duplicates, outliers, level

positional arguments:
  files

options:
  -h, --help  show this help message and exit
  --force     the set spans a force axis: flag FORCE_GAIN_ONLY when the louder takes are not
              brighter
```

</details>

## timing

A sequence: are the hits too evenly spaced or too alike

<details><summary>Usage and options</summary>

```text
usage: sfx.py timing [-h] file

a sequence: are the hits too evenly spaced or too alike

positional arguments:
  file

options:
  -h, --help  show this help message and exit
```

</details>

## find

Search a library by sound: files, or takes inside long files, ranked by likeness to a query

<details><summary>Usage and options</summary>

```text
usage: sfx.py find [-h] [--top TOP] [--segments] [--segment-over SEGMENT_OVER]
                   [--segment-max SEGMENT_MAX] [--env-weight ENV_WEIGHT] [--flat]
                   [--max-files MAX_FILES]
                   query library [library ...]

search a library by sound: files, or takes inside long files, ranked by likeness to a query

positional arguments:
  query                 the sound to match: a take, a sketch or a vocal imitation
  library               folders (searched with subfolders) or files

options:
  -h, --help            show this help message and exit
  --top TOP
  --segments            split long files at their onsets and rank each take inside
  --segment-over SEGMENT_OVER
                        seconds: only files longer than this are split
  --segment-max SEGMENT_MAX
                        seconds: longest segment kept
  --env-weight ENV_WEIGHT
                        weight of the envelope gap against the spectrum gap
  --flat                do not search subfolders
  --max-files MAX_FILES
```

</details>

## compare

A reference against its re-encoded or re-synthesized copy: band error over time, envelope, spectrum

<details><summary>Usage and options</summary>

```text
usage: sfx.py compare [-h] [--floor FLOOR] [--seconds SECONDS] [--model-floor TEST2] ref test

a reference against its re-encoded or re-synthesized copy: band error over time, envelope,
spectrum

positional arguments:
  ref
  test

options:
  -h, --help           show this help message and exit
  --floor FLOOR        dB under the reference's loudest band cell that still counts
  --seconds SECONDS    compare at most this much from the start
  --model-floor TEST2  a second render of TEST with another seed: report the floor and judge the
                       excess
```

</details>

## onsets

Onset times; --truth scores recall per SNR band

<details><summary>Usage and options</summary>

```text
usage: sfx.py onsets [-h] [--truth TRUTH] [--tol-ms TOL_MS] [--merge-ms MERGE_MS]
                     [--rise-db RISE_DB]
                     file

onset times; --truth scores recall per SNR band

positional arguments:
  file

options:
  -h, --help           show this help message and exit
  --truth TRUTH        truth.json from mixtest
  --tol-ms TOL_MS
  --merge-ms MERGE_MS
  --rise-db RISE_DB    dB the level must jump over its local median; 10 from known-placement
                       mixes, see references/thresholds.md
```

</details>

## mixtest

A mix with known placements to try onsets on: mix.wav and truth.json

<details><summary>Usage and options</summary>

```text
usage: sfx.py mixtest [-h] --hits HITS --bed BED [--snr SNR] [--count COUNT] [--gap GAP]
                      [--seed SEED] --out OUT

a mix with known placements to try onsets on: mix.wav and truth.json

options:
  -h, --help     show this help message and exit
  --hits HITS    a folder of one-shot WAVs, or one WAV
  --bed BED
  --snr SNR      dB values, cycled over the hits
  --count COUNT
  --gap GAP      seconds between hits, at least half the longest hit
  --seed SEED
  --out OUT
```

</details>

## degrade

Plant a known fault, to test the checks

<details><summary>Usage and options</summary>

```text
usage: sfx.py degrade [-h] --fault {click,dc,clip,cut-head,cut-tail,seam,noise,pad}
                      [--amount AMOUNT] [--at AT] [--seed SEED]
                      input out

plant a known fault, to test the checks

positional arguments:
  input
  out

options:
  -h, --help            show this help message and exit
  --fault {click,dc,clip,cut-head,cut-tail,seam,noise,pad}
  --amount AMOUNT
  --at AT
  --seed SEED
```

</details>

## edit

Trim, fade, gain, pitch, stretch, reverse, convolve, dc, tidy, softclip, highpass, lowpass, bell

<details><summary>Usage and options</summary>

```text
usage: sfx.py edit [-h]
                   --op {tidy,trim,fade,gain,peak,pitch,stretch,reverse,convolve,dc,compress,softclip,highpass,lowpass,bell}
                   [--hz HZ] [--q Q] [--stages STAGES] [--ratio RATIO] [--knee KNEE]
                   [--makeup MAKEUP] [--value VALUE] [--start START] [--end END]
                   [--fade-in FADE_IN] [--fade-out FADE_OUT] [--ir IR] [--wet-db WET_DB]
                   [--override-licence]
                   input out

trim, fade, gain, pitch, stretch, reverse, convolve, dc, tidy, softclip, highpass, lowpass, bell

positional arguments:
  input
  out

options:
  -h, --help            show this help message and exit
  --op {tidy,trim,fade,gain,peak,pitch,stretch,reverse,convolve,dc,compress,softclip,highpass,lowpass,bell}
  --hz HZ               highpass, lowpass, bell: corner or centre frequency
  --q Q                 filter Q (default 0.707 for pass filters, 1 for bell; higher is narrower)
  --stages STAGES       highpass, lowpass: filters in series, 12 dB per octave each (1 to 4)
  --ratio RATIO         compress: ratio above --value dB (default -6)
  --knee KNEE           compress: soft knee width in dB (0 = hard knee)
  --makeup MAKEUP       compress: make-up gain in dB after compression
  --value VALUE
  --start START
  --end END
  --fade-in FADE_IN
  --fade-out FADE_OUT
  --ir IR
  --wet-db WET_DB       convolve: wet level in dB against the dry RMS before the --value mix
                        (default 0 = matched)
  --override-licence    edit despite a no-derivatives licence; say why to the user
```

</details>

## layer

Stack parts with offsets, aligned on their peaks

<details><summary>Usage and options</summary>

```text
usage: sfx.py layer [-h] --out OUT [--gains GAINS] [--offsets OFFSETS] [--align {peak,start}]
                    [--recipe {bigger,pitch,offset}] [--override-licence]
                    files [files ...]

stack parts with offsets, aligned on their peaks

positional arguments:
  files

options:
  -h, --help            show this help message and exit
  --out OUT
  --gains GAINS
  --offsets OFFSETS
  --align {peak,start}
  --recipe {bigger,pitch,offset}
                        build the layers from one file
  --override-licence    edit despite a no-derivatives licence; say why to the user
```

</details>

## vary

A variation set from one or more sources

<details><summary>Usage and options</summary>

```text
usage: sfx.py vary [-h] --out OUT [--name NAME] [--count COUNT] [--pitch PITCH] [--gain GAIN]
                   [--seed SEED] [--override-licence]
                   files [files ...]

a variation set from one or more sources

positional arguments:
  files

options:
  -h, --help          show this help message and exit
  --out OUT
  --name NAME
  --count COUNT
  --pitch PITCH
  --gain GAIN
  --seed SEED
  --override-licence  edit despite a no-derivatives licence; say why to the user
```

</details>

## sequence

Place single hits into a walk or run with uneven timing

<details><summary>Usage and options</summary>

```text
usage: sfx.py sequence [-h] --out OUT [--count COUNT] [--gap GAP] [--jitter JITTER] [--limp LIMP]
                       [--gain GAIN] [--breaks BREAKS] [--walkers WALKERS] [--seed SEED]
                       [--override-licence]
                       files [files ...]

place single hits into a walk or run with uneven timing

positional arguments:
  files

options:
  -h, --help          show this help message and exit
  --out OUT
  --count COUNT
  --gap GAP
  --jitter JITTER
  --limp LIMP         factor for every second gap, 0.5 to 2: 1.03 makes it 3 percent longer,
                      because feet differ
  --gain GAIN
  --breaks BREAKS     comma-separated cut times; timing restarts after each
  --walkers WALKERS   3+ = group bed: each walker gets its own phase and pace
  --seed SEED
  --override-licence  edit despite a no-derivatives licence; say why to the user
```

</details>

## loop

Make a seamless loop and score the seam

<details><summary>Usage and options</summary>

```text
usage: sfx.py loop [-h] [--crossfade CROSSFADE] [--law {auto,power,gain}] [--override-licence]
                   input out

make a seamless loop and score the seam

positional arguments:
  input
  out

options:
  -h, --help            show this help message and exit
  --crossfade CROSSFADE
  --law {auto,power,gain}
                        crossfade law: power for uncorrelated beds, gain for a hum or one take
                        against itself; auto sets it from the head-tail correlation
  --override-licence    edit despite a no-derivatives licence; say why to the user
```

</details>

## record-sheet

A recording plan for the sounds someone will record

<details><summary>Usage and options</summary>

```text
usage: sfx.py record-sheet [-h] [--out OUT] [--all] list

a recording plan for the sounds someone will record

positional arguments:
  list

options:
  -h, --help  show this help message and exit
  --out OUT
  --all       every sound, not only those with a record route
```

</details>

## avsync

Sound against picture: audio onsets vs video motion, lag and match rate (needs ffmpeg)

<details><summary>Usage and options</summary>

```text
usage: sfx.py avsync [-h] --video VIDEO [--audio AUDIO] [--fps FPS] [--tol TOL]
                     [--max-lag MAX_LAG] [--json]

sound against picture: audio onsets vs video motion, lag and match rate (needs ffmpeg)

options:
  -h, --help         show this help message and exit
  --video VIDEO
  --audio AUDIO      a separate mix; default is the video's own audio track
  --fps FPS          rate the picture is read at
  --tol TOL          match tolerance and lag limit, in frames
  --max-lag MAX_LAG  largest offset in seconds counted toward the lag
  --json             accepted for symmetry; output is always JSON
```

</details>

## scene

Move sources through a room by a plan, or hear them from a camera track: pan, distance, reverb send (stereo)

<details><summary>Usage and options</summary>

```text
usage: sfx.py scene [-h] --plan PLAN --out OUT [--report REPORT] [--sr SR] [--width WIDTH]
                    [--override-licence]

move sources through a room by a plan, or hear them from a camera track: pan, distance, reverb
send (stereo)

options:
  -h, --help          show this help message and exit
  --plan PLAN         scene.json: duration, room, sources with file, keys [t, az, el, dist],
                      gain_db; events with name, files, rate_per_min; listener (a camera track)
                      with sources at pos [x, y, z]
  --out OUT
  --report REPORT     also write the report JSON here
  --sr SR
  --width WIDTH       side level of the reverb return above 1 kHz; 0 is a mono tail
  --override-licence  edit despite a no-derivatives licence; say why to the user
```

</details>

## place

Lay sounds on a timeline by their sync points and report frame errors

<details><summary>Usage and options</summary>

```text
usage: sfx.py place [-h] [--out OUT] [--sr SR] list

lay sounds on a timeline by their sync points and report frame errors

positional arguments:
  list

options:
  -h, --help  show this help message and exit
  --out OUT
  --sr SR
```

</details>

## finish

Level and format per destination

<details><summary>Usage and options</summary>

```text
usage: sfx.py finish [-h] --dest DEST [--ceiling CEILING] [--format FORMAT] [--sr SR]
                     [--bits {16,24}] [--keep-ends] [--override-licence]
                     input out

level and format per destination

positional arguments:
  input
  out

options:
  -h, --help          show this help message and exit
  --dest DEST
  --ceiling CEILING
  --format FORMAT
  --sr SR
  --bits {16,24}
  --keep-ends         skip trim and fades, as for a loop
  --override-licence  edit despite a no-derivatives licence; say why to the user
```

</details>

## level

Level a set to one loudness: partial pull to a target, peak-safe, per-file offsets

<details><summary>Usage and options</summary>

```text
usage: sfx.py level [-h] --out OUT [--target TARGET] [--strength STRENGTH] [--ceiling CEILING]
                    [--offset OFFSET] [--override-licence]
                    files [files ...]

level a set to one loudness: partial pull to a target, peak-safe, per-file offsets

positional arguments:
  files

options:
  -h, --help           show this help message and exit
  --out OUT            folder for the levelled WAVs
  --target TARGET      loudness target, dB of the loudest 50 ms window RMS
  --strength STRENGTH  0..1 of the way to target; 1 flattens every sound
  --ceiling CEILING    peak ceiling dBFS no gain may pass
  --offset OFFSET      PATTERN=dB on file names, e.g. hover_*=-6; first match wins
  --override-licence   edit despite a no-derivatives licence; say why to the user
```

</details>

## name

Build or test a file name

<details><summary>Usage and options</summary>

```text
usage: sfx.py name [-h] [--check CHECK [CHECK ...]] [--style {ucs,short}] [--fx FX]
                   [--catid CATID] [--creator CREATOR] [--source SOURCE] [--user USER]
                   [--index INDEX]

build or test a file name

options:
  -h, --help            show this help message and exit
  --check CHECK [CHECK ...]
  --style {ucs,short}
  --fx FX
  --catid CATID
  --creator CREATOR
  --source SOURCE
  --user USER
  --index INDEX
```

</details>

## sheet

Waveform PNG for looking

<details><summary>Usage and options</summary>

```text
usage: sfx.py sheet [-h] --out OUT [--width WIDTH] files [files ...]

waveform PNG for looking

positional arguments:
  files

options:
  -h, --help     show this help message and exit
  --out OUT
  --width WIDTH
```

</details>

## review

One clip to listen to, with times

<details><summary>Usage and options</summary>

```text
usage: sfx.py review [-h] [--out OUT] [--blind] [--pairs REAL,MADE [REAL,MADE ...]] [--seed SEED]
                     [--no-match] [--score DIR] [--answers ANSWERS] [--gap GAP] [--match]
                     [files ...]

one clip to listen to, with times

positional arguments:
  files

options:
  -h, --help            show this help message and exit
  --out OUT
  --blind               blind A/B kit from --pairs REAL,MADE into --out DIR, with key.json and
                        clean.json
  --pairs REAL,MADE [REAL,MADE ...]
  --seed SEED
  --no-match            blind: skip loudness matching (to test the clean report)
  --score DIR           score answers against DIR/key.json: hits, n, one-sided binomial p
  --answers ANSWERS     one letter per trial, e.g. ABBA
  --gap GAP
  --match               match peaks for a fair listen
```

</details>

## doc

Cue sheet, implementation sheet or credits, from the list

<details><summary>Usage and options</summary>

```text
usage: sfx.py doc [-h] --kind {cue,impl,credits} [--format {md,csv}] [--out OUT] list

cue sheet, implementation sheet or credits, from the list

positional arguments:
  list

options:
  -h, --help            show this help message and exit
  --kind {cue,impl,credits}
  --format {md,csv}
  --out OUT
```

</details>

## ship

Can this project ship these sounds?

<details><summary>Usage and options</summary>

```text
usage: sfx.py ship [-h] [--picked-only] [--sell-as-pack] list

can this project ship these sounds?

positional arguments:
  list

options:
  -h, --help      show this help message and exit
  --picked-only
  --sell-as-pack
```

</details>

## budget

Disk and memory estimate per category

<details><summary>Usage and options</summary>

```text
usage: sfx.py budget [-h] list

disk and memory estimate per category

positional arguments:
  list

options:
  -h, --help  show this help message and exit
```

</details>

## voices

Replay a game's log of play calls against a voice pool: which sounds it drops, how many voices are enough

<details><summary>Usage and options</summary>

```text
usage: sfx.py voices [-h] --log LOG --pool POOL [--steal {oldest,newest}] [--protect PROTECT] list

replay a game's log of play calls against a voice pool: which sounds it drops, how many voices are
enough

positional arguments:
  list

options:
  -h, --help            show this help message and exit
  --log LOG             CSV of play calls: t (seconds), id, and dur when a call does not last
                        length_s
  --pool POOL           voices the engine plays at once
  --steal {oldest,newest}
                        between equal priorities: stop the oldest voice, or refuse the new call
  --protect PROTECT     flag any loss at or above this priority
```

</details>
