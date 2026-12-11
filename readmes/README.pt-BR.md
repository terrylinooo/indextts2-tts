# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que clona vozes localmente com o IndexTTS-2.5 da bilibili IndexTeam.

## Artigos relacionados

- Teste do modelo: [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## O que faz

- Lê falas em chinês, inglês, japonês, espanhol ou árabe.
- Ajusta a emoção a partir de uma frase.
- Processa falas em lote e registra os seeds para você repetir uma tomada.
- Exporta WAV e MP3 por padrão, com OGG e prévia em HTML opcionais.

## Instalação

Para Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Para Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Ou peça ao seu agente para instalar.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Para instalar só em um projeto, clone em `.claude/skills/indextts2-tts` ou `.agents/skills/indextts2-tts` dentro do projeto. Reinicie o agente se o skill não aparecer.

## Uso

Comece com `doctor`. Revise o plano do `setup` antes de aprovar a instalação. Use uma gravação que você tenha direito de usar.

Para Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

No Codex, digite `$` no lugar de `/` ou escolha o skill em `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Ou só fale

```text
Clone minha voz de me.wav e diga "O build passou, pode publicar."
Leia estas dez falas com a minha voz no IndexTTS, 3 versões de cada
Diga "Finalmente lançamos!" com a minha voz, bem empolgado, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica o sistema, as ferramentas e os arquivos instalados |
| `setup` | Mostra o plano e instala com sua aprovação |
| `clone` | Lê o texto com a voz de referência |
| `codex-rule` | Imprime uma regra do Codex para acesso à GPU |

[JSON em lote e caminhos de saída](../references/troubleshooting.md#batch-files-and-output)

## Hardware

Linux x86-64 com Python 3.9+, incluindo Windows via WSL2 Ubuntu. O motor padrão [audio.cpp](https://github.com/0xShug0/audio.cpp) roda em gráficos integrados com Vulkan. No macOS (Apple Silicon ou Intel), o audio.cpp usa Metal. O IndexTTS é lento no Metal: cada linha leva cerca do dobro da duração falada. [Requisitos de compilação, backends e tempos](../references/hardware.md)

### Codex e a GPU

Se o Codex não enxergar sua GPU, aprove a execução fora do sandbox ou imprima uma regra permanente.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Veja [onde salvar a regra](../references/troubleshooting.md#gpu_not_visible).

## O que não faz

- Usar vozes embutidas ou falar idiomas além dos cinco listados acima.
- Pronunciar com confiabilidade termos em inglês dentro de falas em chinês. [Como corrigir a pronúncia](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Controlar emoção ou duração com o motor Python.

## Licença

O skill é [MIT](../LICENSE). Os pesos são baixados separadamente sob a bilibili Model Use License. [Resumo da licença e termos originais](../references/license.md)

## Mais do autor

[Ferramentas de IA para desenvolvimento de jogos](https://terryl.in/pt/blog)
