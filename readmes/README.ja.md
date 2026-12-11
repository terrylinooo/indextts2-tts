# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

bilibili IndexTeam の IndexTTS-2.5 でローカルに声をクローンする、Claude Code と Codex 向けの非公式 skill です。

## 関連記事

- モデル実測：[IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## できること

- 中国語、英語、日本語、スペイン語、アラビア語のセリフを読み上げ。
- 一文で感情を調整。
- セリフをまとめて処理し、seed を記録して同じテイクを再現。
- デフォルトで WAV と MP3 を書き出し、OGG と HTML プレビューも選択可能。

## インストール

Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

agent にインストールを頼むこともできます。

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

プロジェクト単位でインストールする場合は、プロジェクト内の `.claude/skills/indextts2-tts` または `.agents/skills/indextts2-tts` に clone します。skill が見つからない場合は agent を再起動してください。

## 使い方

まず `doctor` を実行します。インストールを承認する前に `setup` の計画を確認してください。録音は使用権のあるものを使ってください。

Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Codex では `/` の代わりに `$` を入力するか、`/skills` で skill を選びます。

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### 普通に話しかけるだけでも OK

```text
me.wav から私の声をクローンして「ビルドは通った、リリースしよう。」と言わせて
この 10 行のセリフを IndexTTS で私の声で読んで、各 3 バージョン
「ついにリリースした！」を私の声ですごく興奮した感じで、Godot 用に ogg で
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、ツール、インストール済みファイルをチェック |
| `setup` | 計画を表示し、承認後にインストール |
| `clone` | リファレンスの声でテキストを読み上げ |
| `codex-rule` | Codex で GPU を使うためのルールを出力 |

[バッチ JSON と出力パス](../references/troubleshooting.md#batch-files-and-output)

## ハードウェア

Linux x86-64 と Python 3.9+ が必要です。Windows では WSL2 Ubuntu で動きます。デフォルトの [audio.cpp](https://github.com/0xShug0/audio.cpp) エンジンは Vulkan で内蔵 GPU 上で動きます。macOS（Apple Silicon または Intel）では audio.cpp が Metal で動作します。Metal では IndexTTS は遅く、1 行に読み上げ時間の約 2 倍かかります。[ビルド要件、バックエンド、処理時間](../references/hardware.md)

### Codex と GPU

Codex から GPU が見えない場合は、サンドボックス外での実行を承認するか、永続ルールを出力します。

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

[ルールの保存場所](../references/troubleshooting.md#gpu_not_visible)を参照してください。

## できないこと

- 内蔵ボイスを使うこと、上記 5 言語以外を話すこと。
- 中国語のセリフ内の英単語を安定して発音すること。[発音の直し方](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Python エンジンで感情や長さを制御すること。

## ライセンス

skill は [MIT](../LICENSE) です。重みは別途ダウンロードし、bilibili Model Use License が適用されます。[ライセンスの概要と上流の規約](../references/license.md)

## 作者の関連コンテンツ

[ゲーム開発向け AI ツール](https://terryl.in/ja/blog)
