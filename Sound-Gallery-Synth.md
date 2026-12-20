[Back to the sound gallery](Sound-Gallery)

Every sound here comes from sfxwright with no model and no download. Each video is the sound over its waveform with a playhead: the played part lights up as it sounds. Press play with audio on. Make your own with `--mp4 out.mp4` on `synth` or `patch render`. Run the command beside a sound to get the same file.

From `sfx.py synth`. See [Routes and synth recipes](Routes-and-Synth-Recipes) for every parameter.

**Explosion**.

https://github.com/user-attachments/assets/c5d0c6c7-6293-4de7-a2ff-83f8455d3812

```
python skills/sfxwright/scripts/sfx.py synth explosion --seed 7 --mp4 out.mp4
```

**Fire**.

https://github.com/user-attachments/assets/f83e07af-9d5a-4c93-809b-97314496481e

```
python skills/sfxwright/scripts/sfx.py synth fire --seed 7 --seconds 6 --mp4 out.mp4
```

**Sea** with 2 m waves and a 12 m/s wind.

https://github.com/user-attachments/assets/08ccbcfe-de57-48da-83bc-adb5e93cb83d

```
python skills/sfxwright/scripts/sfx.py synth sea --seed 7 --seconds 8 --hs 2 --wind 12 --mp4 out.mp4
```

**Retro blip**.

https://github.com/user-attachments/assets/87a28f60-033c-4ba1-98f6-8d06378aada1

```
python skills/sfxwright/scripts/sfx.py synth retro --seed 7 --mp4 out.mp4
```

**Breaking glass**.

https://github.com/user-attachments/assets/65306c6a-3572-4486-bdf4-d43444cc3af7

```
python skills/sfxwright/scripts/sfx.py synth shatter --seed 7 --mp4 out.mp4
```

**Sword swing**.

https://github.com/user-attachments/assets/f9f7af6c-fbcd-42bb-a2a5-59e3e9703a2c

```
python skills/sfxwright/scripts/sfx.py synth swing --seed 7 --param thickness=0.006 --mp4 out.mp4
```

**Gunshot**.

https://github.com/user-attachments/assets/6e238df3-c304-4e1c-b8a7-bbe6bc9adc39

```
python skills/sfxwright/scripts/sfx.py synth gunshot --seed 7 --mp4 out.mp4
```

**Ball rolling on wood**.

https://github.com/user-attachments/assets/2dcf403c-fbc9-4d62-927e-555dccf3e930

```
python skills/sfxwright/scripts/sfx.py synth rolling --seed 7 --mp4 out.mp4
```

**Metal scrape**.

https://github.com/user-attachments/assets/bca65013-afaf-42c3-a59c-44999c0ef69d

```
python skills/sfxwright/scripts/sfx.py synth scrape --seed 7 --mp4 out.mp4
```

**Retro menu select**.

https://github.com/user-attachments/assets/a0c8ff1a-d59c-4ae7-a3cb-b831413a6a49

```
python skills/sfxwright/scripts/sfx.py synth retro --seed 7 --param kind=select --mp4 out.mp4
```

**Retro hurt**.

https://github.com/user-attachments/assets/4af7b63a-ffaa-4ff4-8b30-9a872010638c

```
python skills/sfxwright/scripts/sfx.py synth retro --seed 7 --param kind=hurt --mp4 out.mp4
```

**Retro teleport**.

https://github.com/user-attachments/assets/b9e4bdb7-ee3e-4634-81ba-4928dd0d9c14

```
python skills/sfxwright/scripts/sfx.py synth retro --seed 7 --param kind=teleport --mp4 out.mp4
```
