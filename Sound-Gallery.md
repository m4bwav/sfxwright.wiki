# Sound gallery

Every sound here comes from sfxwright with no model and no download. Each video is the sound over its waveform; press play with audio on. Run the command beside a sound to get the same file.

## Synth recipes

From `sfx.py synth`. See [Routes and synth recipes](Routes-and-Synth-Recipes) for every parameter.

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

**Gunshot**: `sfx.py synth gunshot --seed 7`

https://github.com/user-attachments/assets/b6a1cc0e-7d05-43ba-a439-fe3154254f1d

**Ball rolling on wood**: `sfx.py synth rolling --seed 7`

https://github.com/user-attachments/assets/030052c8-66bc-400a-be45-a73921cdfd87

**Metal scrape**: `sfx.py synth scrape --seed 7`

https://github.com/user-attachments/assets/d1235263-76d6-4123-afad-49ddd027069d

**Door hinge squeal**: `sfx.py synth squeal --seed 7`

https://github.com/user-attachments/assets/81472499-ed99-4e0c-90aa-c880fea502c2

## Patches

From the starter patches in `skills/sfxwright/patches`, rendered with `sfx.py patch render`. See [Synth patches](Synth-Patches).

**UI click**: `sfx.py patch render patches/ui_click.json --seed 7`

https://github.com/user-attachments/assets/763b11a3-d9c6-4902-974d-4f4e9e2f04ff

**UI hover**: `sfx.py patch render patches/ui_hover.json --seed 7`

https://github.com/user-attachments/assets/b78a8c58-ac50-4e28-b447-6c07499e064e

**UI confirm**: `sfx.py patch render patches/ui_confirm.json --seed 7`

https://github.com/user-attachments/assets/af4dee1e-84a9-41c4-aa13-985c74df3b40

**Coin**: `sfx.py patch render patches/coin.json --seed 7`

https://github.com/user-attachments/assets/d3b0e072-f45e-4b07-91d1-777e21374dbf

**Whoosh**: `sfx.py patch render patches/whoosh.json --seed 7`

https://github.com/user-attachments/assets/9a76da1e-d480-45fc-b09e-bdd7dfcdef6b

Left out for now: `impact` (check flags NOISE_FLOOR at seed 7) and the `ui_error` patch (check flags CUT_HEAD). A flag means listen, not reject; they come back once someone has listened.
