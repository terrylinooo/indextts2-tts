# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

bilibili IndexTeam의 IndexTTS-2.5로 로컬에서 목소리를 복제하는 Claude Code 및 Codex용 비공식 skill입니다.

## 관련 글

- 모델 실측: [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 기능

- 중국어, 영어, 일본어, 스페인어, 아랍어 대사를 읽습니다.
- 문장 하나로 감정을 조절합니다.
- 대사를 일괄 처리하고 seed를 기록해 같은 테이크를 다시 만들 수 있습니다.
- 기본으로 WAV와 MP3를 내보내고, OGG와 HTML 미리보기도 선택할 수 있습니다.

## 설치

Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

agent에게 설치를 요청해도 됩니다.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

프로젝트 전용으로 설치하려면 프로젝트 안의 `.claude/skills/indextts2-tts` 또는 `.agents/skills/indextts2-tts`에 clone하세요. skill이 보이지 않으면 agent를 다시 시작하세요.

## 사용법

먼저 `doctor`를 실행하세요. 설치를 승인하기 전에 `setup` 계획을 확인하세요. 사용 권한이 있는 녹음을 쓰세요.

Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Codex에서는 `/` 대신 `$`를 입력하거나 `/skills`에서 skill을 고르세요.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### 그냥 말로 해도 됩니다

```text
me.wav로 내 목소리를 복제해서 "빌드 통과했어, 배포하자."라고 말해 줘
IndexTTS로 이 대사 10줄을 내 목소리로 읽어 줘, 줄마다 3가지 버전
"드디어 출시했어!"를 내 목소리로 아주 신나게, Godot용 ogg로
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, 도구, 설치된 파일 점검 |
| `setup` | 계획을 보여주고 승인하면 설치 |
| `clone` | 레퍼런스 목소리로 텍스트 읽기 |
| `codex-rule` | Codex가 GPU를 쓸 수 있게 하는 규칙 출력 |

[배치 JSON과 출력 경로](../references/troubleshooting.md#batch-files-and-output)

## 하드웨어

Linux x86-64와 Python 3.9+가 필요하며, Windows에서는 WSL2 Ubuntu로 쓸 수 있습니다. 기본 [audio.cpp](https://github.com/0xShug0/audio.cpp) 엔진은 Vulkan으로 내장 그래픽에서 실행됩니다. macOS(Apple Silicon 또는 Intel)에서는 audio.cpp가 Metal로 동작합니다. Metal에서 IndexTTS는 느려서 한 줄에 말하는 길이의 약 2배가 걸립니다. [빌드 요구 사항, 백엔드, 소요 시간](../references/hardware.md)

### Codex와 GPU

Codex가 GPU를 인식하지 못하면 샌드박스 밖 실행을 승인하거나 영구 규칙을 출력하세요.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

[규칙 저장 위치](../references/troubleshooting.md#gpu_not_visible)를 참고하세요.

## 할 수 없는 것

- 내장 음성 사용, 위 다섯 언어 외의 언어로 말하기.
- 중국어 대사 속 영어 단어를 안정적으로 발음하기. [발음 수정 방법](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Python 엔진으로 감정이나 길이 제어하기.

## 라이선스

skill은 [MIT](../LICENSE)입니다. 가중치는 따로 내려받으며 bilibili Model Use License가 적용됩니다. [라이선스 요약과 업스트림 약관](../references/license.md)

## 작성자의 다른 글

[게임 개발용 AI 도구](https://terryl.in/ko/blog)
