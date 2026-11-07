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
