# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che clona voci in locale con IndexTTS-2.5 di bilibili IndexTeam.

## Articoli correlati

- Test del modello: [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Cosa fa

- Legge battute in cinese, inglese, giapponese, spagnolo o arabo.
- Regola l’emozione a partire da una frase.
- Elabora le battute in blocco e salva i seed per ripetere una take.
- Esporta WAV e MP3 di default, con OGG e anteprima HTML opzionali.

## Installazione

Per Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Per Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Oppure chiedi al tuo agente di installarlo.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Per installarlo solo in un progetto, clona in `.claude/skills/indextts2-tts` o `.agents/skills/indextts2-tts` dentro il progetto. Riavvia l’agente se lo skill non compare.

## Uso

Inizia con `doctor`. Controlla il piano di `setup` prima di approvare l’installazione. Usa una registrazione che hai il diritto di usare.

Per Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

In Codex, digita `$` al posto di `/` oppure scegli lo skill con `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Oppure dillo e basta

```text
Clona la mia voce da me.wav e di' "La build è verde, si rilascia."
Leggi queste dieci battute con la mia voce in IndexTTS, 3 versioni ciascuna
Di' "Finalmente abbiamo lanciato!" con la mia voce, entusiasta, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla sistema, strumenti e file installati |
| `setup` | Mostra il piano e installa con la tua approvazione |
| `clone` | Legge il testo con la voce di riferimento |
| `codex-rule` | Stampa una regola Codex per l’accesso alla GPU |

[JSON batch e percorsi di output](../references/troubleshooting.md#batch-files-and-output)

## Hardware

Linux x86-64 con Python 3.9+, anche su Windows tramite WSL2 Ubuntu. Il motore predefinito [audio.cpp](https://github.com/0xShug0/audio.cpp) gira sulla grafica integrata con Vulkan. Su macOS (Apple Silicon o Intel) audio.cpp usa Metal. IndexTTS è lento su Metal: una riga richiede circa il doppio della sua durata parlata. [Requisiti di build, backend e tempi](../references/hardware.md)

### Codex e la GPU

Se Codex non vede la tua GPU, approva l’esecuzione fuori dalla sandbox oppure stampa una regola permanente.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Vedi [dove salvare la regola](../references/troubleshooting.md#gpu_not_visible).

## Cosa non fa

- Usare voci integrate o parlare lingue diverse dalle cinque elencate sopra.
- Pronunciare in modo affidabile termini inglesi in battute in cinese. [Correggere la pronuncia](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Controllare emozione o durata con il motore Python.

## Licenza

Lo skill è [MIT](../LICENSE). I pesi si scaricano a parte con la bilibili Model Use License. [Sintesi della licenza e termini originali](../references/license.md)

## Altro dall’autore

[Strumenti di IA per lo sviluppo di videogiochi](https://terryl.in/it/blog)
