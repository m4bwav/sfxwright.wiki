# Sound gallery

Every sound here comes from sfxwright with no model and no download. Each video is the sound over its waveform with a playhead: the played part lights up as it sounds. Press play with audio on. Make your own with `--mp4 out.mp4` on `synth` or `patch render`. Run the command beside a sound to get the same file.

## Synth recipes

From `sfx.py synth`. See [Routes and synth recipes](Routes-and-Synth-Recipes) for every parameter.

**Explosion**: `sfx.py synth explosion --seed 7`

https://github.com/user-attachments/assets/c5d0c6c7-6293-4de7-a2ff-83f8455d3812

**Fire**: `sfx.py synth fire --seed 7 --seconds 6`

https://github.com/user-attachments/assets/f83e07af-9d5a-4c93-809b-97314496481e

**Sea** with 2 m waves and a 12 m/s wind: `sfx.py synth sea --seed 7 --seconds 8 --hs 2 --wind 12`

https://github.com/user-attachments/assets/08ccbcfe-de57-48da-83bc-adb5e93cb83d

**Retro blip**: `sfx.py synth retro --seed 7`

https://github.com/user-attachments/assets/87a28f60-033c-4ba1-98f6-8d06378aada1

**Breaking glass**: `sfx.py synth shatter --seed 7`

https://github.com/user-attachments/assets/65306c6a-3572-4486-bdf4-d43444cc3af7

**Sword swing**: `sfx.py synth swing --seed 7 --param thickness=0.006`

https://github.com/user-attachments/assets/f9f7af6c-fbcd-42bb-a2a5-59e3e9703a2c

**Gunshot**: `sfx.py synth gunshot --seed 7`

https://github.com/user-attachments/assets/6e238df3-c304-4e1c-b8a7-bbe6bc9adc39

**Ball rolling on wood**: `sfx.py synth rolling --seed 7`

https://github.com/user-attachments/assets/2dcf403c-fbc9-4d62-927e-555dccf3e930

**Metal scrape**: `sfx.py synth scrape --seed 7`

https://github.com/user-attachments/assets/bca65013-afaf-42c3-a59c-44999c0ef69d

**Retro menu select**: `sfx.py synth retro --seed 7 --param kind=select`

https://github.com/user-attachments/assets/a0c8ff1a-d59c-4ae7-a3cb-b831413a6a49

**Retro hurt**: `sfx.py synth retro --seed 7 --param kind=hurt`

https://github.com/user-attachments/assets/4af7b63a-ffaa-4ff4-8b30-9a872010638c

**Retro teleport**: `sfx.py synth retro --seed 7 --param kind=teleport`

https://github.com/user-attachments/assets/b9e4bdb7-ee3e-4634-81ba-4928dd0d9c14

## Patches

From the starter patches in `skills/sfxwright/patches`, rendered with `sfx.py patch render`. See [Synth patches](Synth-Patches).

**UI click**: `sfx.py patch render patches/ui_click.json --seed 7`

https://github.com/user-attachments/assets/b087435d-0f6c-4f76-a3dc-3da09339a358

**UI hover**: `sfx.py patch render patches/ui_hover.json --seed 7`

https://github.com/user-attachments/assets/ec27bee3-4b61-4310-afce-32294b90c591

**UI confirm**: `sfx.py patch render patches/ui_confirm.json --seed 7`

https://github.com/user-attachments/assets/180f02ca-bd57-4ec0-8642-4d8b4f69c114

**Coin**: `sfx.py patch render patches/coin.json --seed 7`

https://github.com/user-attachments/assets/1b636ad0-65ce-44e1-a7ef-00f64b58c696

**Whoosh**: `sfx.py patch render patches/whoosh.json --seed 7`

https://github.com/user-attachments/assets/db227371-a83c-4865-bac3-eed38633dd5a

Left out for now: `impact` (check flags NOISE_FLOOR at seed 7) and the `ui_error` patch (check flags CUT_HEAD). A flag means listen, not reject; they come back once someone has listened.
