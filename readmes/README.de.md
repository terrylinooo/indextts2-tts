# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex zum lokalen Stimmenklonen mit IndexTTS-2.5 von bilibili IndexTeam.

## Verwandte Artikel

- Praxistest: [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Funktionen

- Liest Zeilen auf Chinesisch, Englisch, Japanisch, Spanisch oder Arabisch.
- Passt die Emotion anhand eines Satzes an.
- Verarbeitet Zeilen gebündelt und speichert Seeds, damit du einen Take wiederholen kannst.
- Exportiert standardmäßig WAV und MP3, optional OGG und eine HTML-Vorschau.

## Installation

Für Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Für Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Oder bitte deinen Agent, ihn zu installieren.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Für eine Installation nur im Projekt klonst du in `.claude/skills/indextts2-tts` oder `.agents/skills/indextts2-tts` im Projekt. Starte den Agent neu, wenn der Skill fehlt.

## Verwendung

Beginne mit `doctor`. Prüfe den `setup`-Plan, bevor du die Installation freigibst. Verwende eine Aufnahme, die du nutzen darfst.

Für Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

In Codex tippst du `$` statt `/` oder wählst den Skill über `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Oder sag es einfach

```text
Klone meine Stimme aus me.wav und sag „Der Build ist grün, ab damit.“
Lies diese zehn Zeilen mit meiner Stimme in IndexTTS, je 3 Versionen
Sag „Wir haben endlich gelauncht!“ mit meiner Stimme, richtig begeistert, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, Tools und installierte Dateien |
| `setup` | Zeigt den Plan und installiert nach Freigabe |
| `clone` | Liest Text mit der Referenzstimme |
| `codex-rule` | Gibt eine Codex-Regel für den GPU-Zugriff aus |

[Batch-JSON und Ausgabepfade](../references/troubleshooting.md#batch-files-and-output)

## Hardware

Linux x86-64 mit Python 3.9+, auch Windows über WSL2 Ubuntu. Die Standard-Engine [audio.cpp](https://github.com/0xShug0/audio.cpp) läuft per Vulkan auf integrierter Grafik. Unter macOS (Apple Silicon oder Intel) läuft audio.cpp mit Metal. IndexTTS ist auf Metal langsam: Eine Zeile braucht etwa doppelt so lange, wie sie gesprochen dauert. [Build-Voraussetzungen, Backends und Laufzeiten](../references/hardware.md)

### Codex und die GPU

Wenn Codex deine GPU nicht sieht, erlaube die Ausführung außerhalb der Sandbox oder gib eine dauerhafte Regel aus.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Siehe [wo die Regel gespeichert wird](../references/troubleshooting.md#gpu_not_visible).

## Was es nicht kann

- Eingebaute Stimmen nutzen oder andere Sprachen als die fünf oben genannten sprechen.
- Englische Begriffe in chinesischen Zeilen zuverlässig aussprechen. [Aussprache korrigieren](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Emotion oder Dauer mit der Python-Engine steuern.

## Lizenz

Der Skill steht unter [MIT](../LICENSE). Die Gewichte lädst du separat unter der bilibili Model Use License herunter. [Lizenzübersicht und Upstream-Bedingungen](../references/license.md)

## Mehr vom Autor

[KI-Tools für die Spieleentwicklung](https://terryl.in/de/blog)
