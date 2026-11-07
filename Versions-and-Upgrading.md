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
- **Route rankings.** They should move once listening results exist.
- **`sounds.json`.** It changes only with a schema bump.
