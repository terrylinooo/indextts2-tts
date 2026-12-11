# indextts2-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，用 bilibili IndexTeam 的 IndexTTS-2.5 在本機複製聲音。

## 相關文章

- 模型實測：[IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 功能

- 朗讀中文、英文、日文、西班牙文或阿拉伯文台詞。
- 用一句話描述來調整情緒。
- 批次處理台詞並記錄 seed，方便重現同一個版本。
- 預設匯出 WAV 和 MP3，也可以輸出 OGG 和 HTML 預覽頁。

## 安裝

Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

或者請你的 agent 幫你安裝。

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

只想裝在單一專案時，clone 到專案裡的 `.claude/skills/indextts2-tts` 或 `.agents/skills/indextts2-tts`。看不到 skill 時，請重新啟動 agent。

## 使用

先執行 `doctor`。同意安裝前，先看過 `setup` 列出的計畫。請使用你有權使用的錄音。

Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Codex 用 `$` 取代 `/`，或從 `/skills` 選擇這個 skill。

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### 或者直接說

```text
用 me.wav 複製我的聲音，然後說「建置通過了，上線吧。」
用 IndexTTS 以我的聲音唸這十句台詞，每句 3 個版本
用我的聲音說「我們終於上線了！」，要非常興奮，輸出 Godot 用的 ogg
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 檢查系統、工具和已安裝的檔案 |
| `setup` | 顯示計畫，經你同意後安裝 |
| `clone` | 用參考錄音的聲音朗讀文字 |
| `codex-rule` | 輸出讓 Codex 使用 GPU 的規則 |

[批次 JSON 與輸出路徑](../references/troubleshooting.md#batch-files-and-output)

## 硬體

需要 Linux x86-64 與 Python 3.9+，Windows 可以透過 WSL2 Ubuntu 使用。預設的 [audio.cpp](https://github.com/0xShug0/audio.cpp) 引擎透過 Vulkan 在內顯上執行。在 macOS（Apple Silicon 或 Intel）上，audio.cpp 使用 Metal 執行。IndexTTS 在 Metal 上較慢，每句約需朗讀長度的兩倍時間。[編譯需求、後端與執行時間](../references/hardware.md)

### Codex 與 GPU

如果 Codex 看不到你的 GPU，請允許在 sandbox 外執行，或輸出一條常駐規則。

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

參考[規則要存在哪裡](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 使用內建聲音，或說上面五種以外的語言。
- 在中文台詞裡穩定唸出英文詞。[發音修正](../references/text-and-languages.md#english-words-inside-chinese-lines)
- 用 Python 引擎控制情緒或長度。

## 授權

skill 採用 [MIT](../LICENSE) 授權。模型權重需另外下載，適用 bilibili Model Use License。[授權摘要與上游條款](../references/license.md)

## 作者的其他內容

[遊戲開發 AI 工具](https://terryl.in/zh-tw/blog)
