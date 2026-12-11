# Batch files, output and troubleshooting

## Batch files and output

`--jobs lines.json` takes a JSON list. audio.cpp loads once per seed, language and emotion group. Python loads once per invocation.

```json
[{"id": "l01", "text": "..."}, {"id": "l02", "text": "...", "emotion": "..."}, {"id": "l03", "text": "Hola, ¿qué tal?", "language": "es"}]
```

`--dry-run` prints the commands without generating audio. Seeds are random unless set with `--seed`, which increments for each take.

Output goes to `./indextts2-tts-output/<time>-<name>/` by default. `raw/` holds untouched WAVs. `manifest.json` records text, original text when converted, reference, seeds, engine and timings. `index.html` lists successful takes with their text.

With ffmpeg, post-processing trims silence, adds a 30 ms fade-out and normalizes to -16 LUFS. Install ffmpeg for processed audio or use `--no-post` to keep only raw WAV audio.

## Missing engine or model

For “audiocpp_cli not found” or “Model missing”, show the `setup` plan and get approval before running `setup --yes`. `clone` never installs an engine or main model.

For “was built without IndexTTS”, setup adds the `index_tts2` family and keeps the compiled-in families. The model file identifies the version, including 2.5.

## Vulkan build fails

Install Vulkan headers and shaderc (`glslc`), or set `VULKAN_SDK=/path/to/sdk`. Setup adds the SDK's `include`, `lib` and `bin` directories to `CPATH`, `LIBRARY_PATH` and `PATH`.

## GPU_NOT_VISIBLE

If the GPU works in a terminal, the agent sandbox may be hiding it. In Codex, approve running outside the sandbox for one run. For persistent access, run `python3 scripts/indextts2_tts.py codex-rule` from the skill folder, save the rule to `~/.codex/rules/indextts2-tts.rules` and restart Codex. The rule allows this script to run outside the sandbox. For CPU fallback, show `setup --backend cpu` first, then run `setup --backend cpu --yes` after approval.

## OpenCC is missing

Setup installs `opencc-python-reimplemented` in a small venv. A system `opencc` command or Python module also works.

## Python first run or disk errors

See [first-run timings](hardware.md#measured-speed) if generation seems stuck. If installation reports `No space left on device` (for example while unpacking pandas), point `INDEXTTS2_TTS_HOME` to a larger disk. Setup puts the uv and Hugging Face caches there by default to avoid filling `~/.cache`.

## Emotion or duration rejected

Use `--engine audiocpp` for `--emotion` or `--duration-scale`.
