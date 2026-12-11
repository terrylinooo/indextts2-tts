# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que clona voces en local con IndexTTS-2.5 de bilibili IndexTeam.

## Artículos relacionados

- Prueba del modelo: [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Qué hace

- Lee líneas en chino, inglés, japonés, español o árabe.
- Ajusta la emoción a partir de una frase.
- Procesa líneas por lotes y guarda los seeds para repetir una toma.
- Exporta WAV y MP3 por defecto, con OGG y vista previa HTML opcionales.

## Instalación

Para Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Para Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

O pide a tu agente que lo instale.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Para instalarlo solo en un proyecto, clona en `.claude/skills/indextts2-tts` o `.agents/skills/indextts2-tts` dentro del proyecto. Reinicia el agente si no aparece el skill.

## Uso

Empieza con `doctor`. Revisa el plan de `setup` antes de aprobar la instalación. Usa una grabación que tengas derecho a usar.

Para Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

En Codex, escribe `$` en lugar de `/` o elige el skill con `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### O simplemente dilo

```text
Clona mi voz de me.wav y di "La build está en verde, a producción."
Lee estas diez líneas con mi voz en IndexTTS, 3 versiones de cada una
Di "¡Por fin lo lanzamos!" con mi voz, muy emocionado, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa el sistema, las herramientas y los archivos instalados |
| `setup` | Muestra el plan e instala con tu aprobación |
| `clone` | Lee el texto con la voz de referencia |
| `codex-rule` | Imprime una regla de Codex para acceder a la GPU |

[JSON por lotes y rutas de salida](../references/troubleshooting.md#batch-files-and-output)

## Hardware

Linux x86-64 con Python 3.9+, incluido Windows mediante WSL2 Ubuntu. El motor [audio.cpp](https://github.com/0xShug0/audio.cpp) por defecto funciona en gráficos integrados con Vulkan. En macOS (Apple Silicon o Intel), audio.cpp usa Metal. IndexTTS es lento en Metal: cada línea tarda unas dos veces su duración hablada. [Requisitos de compilación, backends y tiempos](../references/hardware.md)

### Codex y la GPU

Si Codex no ve tu GPU, aprueba la ejecución fuera del sandbox o imprime una regla permanente.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Consulta [dónde guardar la regla](../references/troubleshooting.md#gpu_not_visible).

## Qué no puede hacer

- Usar voces integradas ni hablar idiomas fuera de los cinco indicados.
- Pronunciar de forma fiable términos en inglés dentro de líneas en chino. [Cómo corregir la pronunciación](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Controlar la emoción o la duración con el motor de Python.

## Licencia

El skill es [MIT](../LICENSE). Los pesos se descargan aparte bajo la bilibili Model Use License. [Resumen de la licencia y términos originales](../references/license.md)

## Más del autor

[Herramientas de IA para desarrollo de videojuegos](https://terryl.in/es/blog)
