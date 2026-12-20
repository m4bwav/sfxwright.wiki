[Back to the sound gallery](Sound-Gallery)

Every sound here comes from sfxwright with no model and no download. Each video is the sound over its waveform with a playhead: the played part lights up as it sounds. Press play with audio on. Make your own with `--mp4 out.mp4` on `synth` or `patch render`. Run the command beside a sound to get the same file.

From the starter patches in `skills/sfxwright/patches`, rendered with `sfx.py patch render`. See [Synth patches](Synth-Patches).

**UI click**.

https://github.com/user-attachments/assets/b087435d-0f6c-4f76-a3dc-3da09339a358

```
python skills/sfxwright/scripts/sfx.py patch render patches/ui_click.json --seed 7 --mp4 out.mp4
```

**UI hover**.

https://github.com/user-attachments/assets/ec27bee3-4b61-4310-afce-32294b90c591

```
python skills/sfxwright/scripts/sfx.py patch render patches/ui_hover.json --seed 7 --mp4 out.mp4
```

**UI confirm**.

https://github.com/user-attachments/assets/180f02ca-bd57-4ec0-8642-4d8b4f69c114

```
python skills/sfxwright/scripts/sfx.py patch render patches/ui_confirm.json --seed 7 --mp4 out.mp4
```

**Coin**.

https://github.com/user-attachments/assets/1b636ad0-65ce-44e1-a7ef-00f64b58c696

```
python skills/sfxwright/scripts/sfx.py patch render patches/coin.json --seed 7 --mp4 out.mp4
```

**Whoosh**.

https://github.com/user-attachments/assets/db227371-a83c-4865-bac3-eed38633dd5a

```
python skills/sfxwright/scripts/sfx.py patch render patches/whoosh.json --seed 7 --mp4 out.mp4
```

Left out for now: `impact` (check flags NOISE_FLOOR at seed 7) and the `ui_error` patch (check flags CUT_HEAD). A flag means listen, not reject; they come back once someone has listened.
