# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill non officiel pour Claude Code et Codex qui clone des voix en local avec IndexTTS-2.5 de bilibili IndexTeam.

## Articles liés

- Test du modèle: [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Fonctionnalités

- Lit des répliques en chinois, anglais, japonais, espagnol ou arabe.
- Ajuste l’émotion à partir d’une phrase.
- Traite les répliques par lots et enregistre les seeds pour refaire une prise.
- Exporte en WAV et MP3 par défaut, avec OGG et aperçu HTML en option.

## Installation

Pour Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Pour Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Ou demandez à votre agent de l’installer.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Pour une installation limitée à un projet, clonez dans `.claude/skills/indextts2-tts` ou `.agents/skills/indextts2-tts` dans le projet. Redémarrez l’agent si le skill n’apparaît pas.

## Utilisation

Commencez par `doctor`. Relisez le plan de `setup` avant d’approuver l’installation. Utilisez un enregistrement que vous avez le droit d’utiliser.

Pour Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Pour Codex, tapez `$` à la place de `/` ou choisissez le skill avec `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Ou dites-le simplement

```text
Clone ma voix depuis me.wav et dis « Le build est vert, on livre. »
Lis ces dix répliques avec ma voix via IndexTTS, 3 versions chacune
Dis « On a enfin lancé ! » avec ma voix, très enthousiaste, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le système, les outils et les fichiers installés |
| `setup` | Affiche le plan et installe après approbation |
| `clone` | Lit le texte avec la voix de référence |
| `codex-rule` | Affiche une règle Codex pour l’accès au GPU |

[JSON de lot et chemins de sortie](../references/troubleshooting.md#batch-files-and-output)

## Matériel

Linux x86-64 avec Python 3.9+, y compris Windows via WSL2 Ubuntu. Le moteur [audio.cpp](https://github.com/0xShug0/audio.cpp) par défaut tourne sur la puce graphique intégrée avec Vulkan. Sous macOS (Apple Silicon ou Intel), audio.cpp utilise Metal. IndexTTS est lent sur Metal : une ligne prend environ deux fois sa durée parlée. [Prérequis de compilation, backends et temps](../references/hardware.md)

### Codex et le GPU

Si Codex ne voit pas votre GPU, autorisez l’exécution hors du sandbox ou affichez une règle permanente.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Voir [où enregistrer la règle](../references/troubleshooting.md#gpu_not_visible).

## Limites

- Utiliser des voix intégrées ou parler d’autres langues que les cinq ci-dessus.
- Prononcer de façon fiable les termes anglais dans des répliques en chinois. [Corriger la prononciation](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Contrôler l’émotion ou la durée avec le moteur Python.

## Licence

Le skill est sous [MIT](../LICENSE). Les poids se téléchargent séparément, sous la bilibili Model Use License. [Résumé de la licence et conditions en amont](../references/license.md)

## Du même auteur

[Outils d’IA pour le développement de jeux](https://terryl.in/fr/blog)
