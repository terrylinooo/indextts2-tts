---
name: indextts2-tts
description: Clone a voice locally with IndexTTS-2.5 in Chinese, English, Japanese, Spanish or Arabic. Use for voice cloning, dialogue batches or emotion in a cloned voice, including /indextts2-tts and $indextts2-tts requests.
argument-hint: "[setup|doctor|clone] <text>"
---

# IndexTTS-2.5 voice cloning

Run `python3 <skill-dir>/scripts/indextts2_tts.py` from the user's project folder. `<skill-dir>` contains this file. Use `--help` after a subcommand for its flags. Pass `--text` as one safely quoted argument or use `--text-file` for raw user text.

## Check and set up

- Run `doctor` first and explain the result for a `doctor` request. It is read-only.
- If setup is requested or the engine or model is missing, run `setup` without `--yes` and show the download sizes and write locations. Run the same command with `--yes` only after the user agrees. If the sandbox blocks installation, request permission or give the user the exact command.
- Use [engine and setup details](references/hardware.md) to choose a backend. Tell the user about the Python engine's first-run downloads and timing before they choose it.
- For an empty invocation, show the [usage examples](README.md#use). For `say` or a built-in voice request, explain that IndexTTS only clones and ask for a reference or suggest a model with built-in voices.

## Before cloning

Ask for a recording of the user's own voice or one they confirm they have the right to use. Use 5–10 seconds of one speaker with no music, noise or echo. Prefer WAV. ffmpeg converts formats such as m4a and mp3. `--ref-text` is ignored. Prefer a native speaker for Japanese, Spanish or Arabic. Ask about emotion and takes if unspecified.

## Generate

| Request | CLI mapping |
|---|---|
| “Clone my voice from me.wav and say …” | `clone --ref me.wav --text "..."` |
| “Sound sad” or “make it excited” | `--emotion "<one sentence as the speaker would say it>"` |
| “Stronger” or “softer” emotion | `--emotion-alpha` (0–1, default 1) |
| “3 versions” | `--n 3` (default 1, max 10 per line) |
| “In Japanese / Spanish / Arabic” | Set the required `--language` to `ja`, `es` or `ar` |
| “Slower” | `--duration-scale 1.2` |
| “As ogg for Godot” | `--formats mp3,ogg` |
| A list of lines | `--jobs lines.json` |
| “Same as before” | In `manifest.json`, use `original_text` if present, otherwise `text`, plus the reference and `--seed` |

```text
python3 <skill-dir>/scripts/indextts2_tts.py clone --ref <ref.wav> --text "<line>" --request "<user's words>" --name <short-name> [--n N] [--emotion "<sentence>"] [--language ja]
python3 <skill-dir>/scripts/indextts2_tts.py clone --ref <ref.wav> --jobs lines.json [--n N]
```

Read [text and language guidance](references/text-and-languages.md) before the first batch. See [batch format, output and fixes](references/troubleshooting.md) for job files, `--dry-run` or `GPU_NOT_VISIBLE`. Report the generated files and preview page.

On the first generation per project, remind the user that the weights use the bilibili Model Use License, with conditions on commercial use and reuse for AI training. Ask them to read the full terms before commercial use. [License details](references/license.md)

## Hands-on test

[IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning)
