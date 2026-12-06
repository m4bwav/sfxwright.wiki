Errors a missing or wrong prerequisite gives, and their fixes. For errors from `sfx.py` itself, see [Errors and edge cases](Errors-and-Edge-Cases).

## Python

- **`'python' is not recognized as the name of a cmdlet`** (Windows) or **`python: command not found`** (macOS, Linux). Python is missing or not on the PATH. See [Install Python](Install-Python). On macOS and Linux, try `python3`.
- **Typing `python` opens the Microsoft Store.** A Windows shortcut stands in for Python. Install it from python.org ([Install Python](Install-Python#windows)).
- **`SyntaxError` when `sfx.py` starts.** The Python is older than 3.9. Install a newer one.

## ffmpeg

- **`ffmpeg not found; this step needs it (use WAV input, or install ffmpeg)`.** See [Install ffmpeg](Install-Ffmpeg), or convert the input to WAV first. If you just installed it, open a new terminal or restart the agent.

## ComfyUI

- **`gen` fails and `doctor` shows `"comfyui": []`.** No ComfyUI answered. Start it, or set `SFX_COMFY_URLS` ([Install ComfyUI](Install-ComfyUI)). `gen --workflow-out` still writes the workflow.
- **`doctor` lists the host with `"routes": []`.** That ComfyUI has no audio model yet ([Get an audio model](Install-ComfyUI#get-an-audio-model)).
