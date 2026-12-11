# indextts2-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for local voice cloning with bilibili IndexTeam's IndexTTS-2.5.

## Hands-on tests

- Hands-on test: [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## What it does

- Reads lines in Chinese, English, Japanese, Spanish or Arabic.
- Adjusts emotion from a sentence.
- Batches lines and records seeds so you can repeat a take.
- Exports WAV and MP3 by default, with optional OGG and an HTML preview.

## Install

For Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

For Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Or ask your agent to install it.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

For a project-only install, clone into `.claude/skills/indextts2-tts` or `.agents/skills/indextts2-tts` in the project. Restart the agent if the skill is missing.

## Use

Start with `doctor`. Review the `setup` plan before approving installation. Use a recording you have the right to use.

For Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

For Codex, type `$` in place of `/` or pick the skill with `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Or just say it

```text
Clone my voice from me.wav and say "The build is green, ship it."
Read these ten lines in my voice with IndexTTS, 3 versions each
Say "We finally launched!" in my voice, really excited, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks the system, tools and installed files |
| `setup` | Shows the plan and installs with approval |
| `clone` | Reads text in the reference voice |
| `codex-rule` | Prints a Codex rule for GPU access |

[Batch JSON and output paths](references/troubleshooting.md#batch-files-and-output)

## Hardware

Linux x86-64 with Python 3.9+, including Windows via WSL2 Ubuntu. The default [audio.cpp](https://github.com/0xShug0/audio.cpp) engine runs on integrated graphics with Vulkan. On macOS (Apple Silicon or Intel), audio.cpp runs on Metal. IndexTTS is slow on Metal: a line takes about twice its spoken length. [Build requirements, backends and timings](references/hardware.md)

### Codex and the GPU

If Codex can't see your GPU, approve running outside the sandbox or print a persistent rule.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

See [where to save the rule](references/troubleshooting.md#gpu_not_visible).

## What it cannot do

- Use built-in voices or speak languages outside the five listed above.
- Reliably pronounce English terms in Chinese lines. [Pronunciation fixes](references/text-and-languages.md#english-words-inside-chinese-lines)
- Control emotion or duration with the Python engine.

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

The skill is [MIT](LICENSE). You download the weights separately under the bilibili Model Use License. [License summary and upstream terms](references/license.md)

## More from the author

[AI tools for game development](https://terryl.in/en/blog)
