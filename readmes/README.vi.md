# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Một skill không chính thức cho Claude Code và Codex để nhân bản giọng nói ngay trên máy bằng IndexTTS-2.5 của bilibili IndexTeam.

## Bài viết liên quan

- Thử nghiệm mô hình: [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Tính năng

- Đọc câu thoại tiếng Trung, tiếng Anh, tiếng Nhật, tiếng Tây Ban Nha hoặc tiếng Ả Rập.
- Điều chỉnh cảm xúc bằng một câu mô tả.
- Xử lý hàng loạt câu thoại và lưu seed để bạn tạo lại đúng bản đó.
- Mặc định xuất WAV và MP3, tùy chọn thêm OGG và trang xem trước HTML.

## Cài đặt

Cho Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Cho Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Hoặc nhờ agent cài giúp.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Để chỉ cài cho một dự án, clone vào `.claude/skills/indextts2-tts` hoặc `.agents/skills/indextts2-tts` trong dự án. Khởi động lại agent nếu không thấy skill.

## Cách dùng

Bắt đầu với `doctor`. Xem kế hoạch của `setup` trước khi đồng ý cài. Dùng bản ghi âm mà bạn có quyền sử dụng.

Cho Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Trong Codex, gõ `$` thay cho `/` hoặc chọn skill bằng `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Hoặc cứ nói thẳng

```text
Nhân bản giọng tôi từ me.wav và nói "Build đã xanh, phát hành thôi."
Đọc mười câu thoại này bằng giọng tôi với IndexTTS, mỗi câu 3 phiên bản
Nói "Cuối cùng chúng ta đã ra mắt!" bằng giọng tôi, thật phấn khích, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra hệ thống, công cụ và các tệp đã cài |
| `setup` | Hiển thị kế hoạch và cài khi bạn đồng ý |
| `clone` | Đọc văn bản bằng giọng tham chiếu |
| `codex-rule` | In ra quy tắc Codex để truy cập GPU |

[JSON hàng loạt và đường dẫn đầu ra](../references/troubleshooting.md#batch-files-and-output)

## Phần cứng

Linux x86-64 với Python 3.9+, kể cả Windows qua WSL2 Ubuntu. Engine mặc định [audio.cpp](https://github.com/0xShug0/audio.cpp) chạy trên đồ họa tích hợp qua Vulkan. Trên macOS (Apple Silicon hoặc Intel), audio.cpp chạy bằng Metal. IndexTTS chạy chậm trên Metal: mỗi câu mất khoảng gấp đôi thời lượng đọc. [Yêu cầu build, backend và thời gian xử lý](../references/hardware.md)

### Codex và GPU

Nếu Codex không thấy GPU, hãy cho phép chạy ngoài sandbox hoặc in ra một quy tắc cố định.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Xem [nơi lưu quy tắc](../references/troubleshooting.md#gpu_not_visible).

## Những gì không làm được

- Dùng giọng có sẵn hoặc nói ngôn ngữ ngoài năm ngôn ngữ ở trên.
- Phát âm ổn định thuật ngữ tiếng Anh trong câu tiếng Trung. [Cách sửa phát âm](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Điều khiển cảm xúc hoặc độ dài với engine Python.

## Giấy phép

Skill dùng giấy phép [MIT](../LICENSE). Trọng số được tải riêng theo bilibili Model Use License. [Tóm tắt giấy phép và điều khoản gốc](../references/license.md)

## Thêm từ tác giả

[Công cụ AI cho phát triển game](https://terryl.in/vi/blog)
