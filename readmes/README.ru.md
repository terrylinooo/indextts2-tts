# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex для локального клонирования голоса с IndexTTS-2.5 от bilibili IndexTeam.

## Статьи по теме

- Тест модели: [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Возможности

- Читает реплики на китайском, английском, японском, испанском или арабском.
- Настраивает эмоцию по одному предложению.
- Обрабатывает реплики пакетом и сохраняет seed, чтобы повторить дубль.
- По умолчанию экспортирует WAV и MP3, по желанию OGG и HTML-предпросмотр.

## Установка

Для Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Для Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Или попросите агента установить его.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Чтобы установить только для проекта, клонируйте в `.claude/skills/indextts2-tts` или `.agents/skills/indextts2-tts` внутри проекта. Если skill не виден, перезапустите агента.

## Использование

Начните с `doctor`. Перед одобрением установки просмотрите план `setup`. Используйте запись, которую вы вправе использовать.

Для Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

В Codex вводите `$` вместо `/` или выберите skill через `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Или просто скажите

```text
Клонируй мой голос из me.wav и скажи «Сборка зелёная, выкатываем.»
Прочитай эти десять реплик моим голосом в IndexTTS, по 3 версии каждой
Скажи «Мы наконец запустились!» моим голосом, очень радостно, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет систему, инструменты и установленные файлы |
| `setup` | Показывает план и устанавливает с вашего одобрения |
| `clone` | Читает текст голосом из референса |
| `codex-rule` | Выводит правило Codex для доступа к GPU |

[Пакетный JSON и пути вывода](../references/troubleshooting.md#batch-files-and-output)

## Оборудование

Linux x86-64 с Python 3.9+, в том числе Windows через WSL2 Ubuntu. Движок по умолчанию [audio.cpp](https://github.com/0xShug0/audio.cpp) работает на встроенной графике через Vulkan. На macOS (Apple Silicon или Intel) audio.cpp работает через Metal. На Metal IndexTTS медленный: строка генерируется примерно вдвое дольше, чем звучит. [Требования к сборке, бэкенды и время](../references/hardware.md)

### Codex и GPU

Если Codex не видит GPU, разрешите запуск вне песочницы или выведите постоянное правило.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

См. [куда сохранить правило](../references/troubleshooting.md#gpu_not_visible).

## Чего он не умеет

- Использовать встроенные голоса или говорить на языках, кроме пяти перечисленных выше.
- Надёжно произносить английские термины в китайских репликах. [Исправление произношения](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Управлять эмоцией или длительностью в движке Python.

## Лицензия

Skill распространяется по [MIT](../LICENSE). Веса скачиваются отдельно по bilibili Model Use License. [Кратко о лицензии и исходные условия](../references/license.md)

## Ещё от автора

[ИИ-инструменты для разработки игр](https://terryl.in/ru/blog)
