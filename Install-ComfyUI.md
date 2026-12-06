**ComfyUI is optional.** sfxwright uses it for one command, `gen`, which makes a sound with an audio model such as Stable Audio 3 or Stable Audio Open. ComfyUI is a free program that runs AI models on your own graphics card. Without it, `synth` still makes many sounds from recipes, and `gen --workflow-out` writes the workflow for you to run elsewhere.

## Hardware

ComfyUI wants an NVIDIA graphics card. The defaults were chosen on a 16 GB RTX 5060 Ti; how much memory the audio models need on smaller cards was not measured here.

## Do you already have it?

If ComfyUI is running, open <http://127.0.0.1:8188> in a browser; you should see its node editor. From a terminal you can ask its API:

```sh
curl http://127.0.0.1:8188/system_stats
```

If it prints a JSON reply with `"comfyui_version"`, skip to [Get an audio model](#get-an-audio-model). If it says it could not connect, ComfyUI is not running or not installed.

## Windows

The official desktop app is the simplest route.

1. Go to <https://www.comfy.org/download> and click the Windows download (it needs an NVIDIA card).
2. Run the installer. It asks where to keep models and files; pick a drive with room.
3. When the window opens, ComfyUI is running.

Or with winget:

```sh
winget install --id Comfy.ComfyUI-Desktop --exact
```

The portable build from <https://github.com/Comfy-Org/ComfyUI/releases> works as well: unpack it and run `run_nvidia_gpu.bat`.

## macOS

Not tested on macOS; written from <https://docs.comfy.org/installation/desktop/overview>, read 2026-12-06. The desktop app needs an Apple Silicon Mac. The audio models sfxwright uses were only run on NVIDIA cards.

## Linux

Not tested on Linux; follow the manual install at <https://docs.comfy.org/installation/manual_install>, read 2026-12-06 (a git clone, then `pip install -r requirements.txt` in a virtual environment).

## Get an audio model

1. In ComfyUI, open **Templates** and pick the audio category.
2. Choose a Stable Audio template. ComfyUI lists the model files it needs and offers to download them.
3. Run it once so the model is in place. `sfx.py gen` then finds the model on its own; `python sfx.py doctor` lists it under `comfyui`.

## Point sfxwright at it

`sfx.py` tries `http://127.0.0.1:8188` and `http://127.0.0.1:8199` unless you set `SFX_COMFY_URLS` to a comma-separated list of hosts, for example a second PC:

```sh
# Windows (PowerShell), for this terminal only
$env:SFX_COMFY_URLS = "http://127.0.0.1:8188,http://192.168.1.20:8188"
# macOS and Linux
export SFX_COMFY_URLS=http://127.0.0.1:8188,http://192.168.1.20:8188
```

## Check the install

```sh
curl http://127.0.0.1:8188/system_stats
```

The start of the reply, from Windows 11 on 2026-12-06:

```text
{"system": {"os": "win32", "ram_total": 65939009536, "ram_free": 12087214080, "comfyui_version": "0.44.2", ...
```

## If something goes wrong

- `doctor` shows `"comfyui": []`: no ComfyUI answered. Start it, or set `SFX_COMFY_URLS` to its address.
- `doctor` lists the host with `"routes": []`: that ComfyUI has no audio model yet. See [Get an audio model](#get-an-audio-model).
- More in [Troubleshooting](Troubleshooting).
