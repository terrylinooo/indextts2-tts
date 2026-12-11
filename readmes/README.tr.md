# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

bilibili IndexTeam’in IndexTTS-2.5 modeliyle yerelde ses klonlayan, Claude Code ve Codex için resmî olmayan bir skill.

## İlgili yazılar

- Model testi: [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Neler yapar

- Çince, İngilizce, Japonca, İspanyolca veya Arapça replikleri okur.
- Duyguyu tek bir cümleyle ayarlar.
- Replikleri toplu işler ve bir kaydı tekrarlayabilmeniz için seed’leri saklar.
- Varsayılan olarak WAV ve MP3 dışa aktarır; OGG ve HTML önizleme isteğe bağlıdır.

## Kurulum

Claude Code için

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Codex için

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Ya da agent’ınızdan kurmasını isteyin.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Yalnızca bir projeye kurmak için projedeki `.claude/skills/indextts2-tts` veya `.agents/skills/indextts2-tts` klasörüne clone edin. Skill görünmezse agent’ı yeniden başlatın.

## Kullanım

`doctor` ile başlayın. Kurulumu onaylamadan önce `setup` planını inceleyin. Kullanma hakkınız olan bir kayıt kullanın.

Claude Code için

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Codex’te `/` yerine `$` yazın ya da skill’i `/skills` ile seçin.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Ya da sadece söyleyin

```text
me.wav dosyasından sesimi klonla ve "Build yeşil, yayına alalım." de
Bu on repliği IndexTTS ile benim sesimle oku, her biri 3 sürüm
"Sonunda yayına çıktık!" cümlesini benim sesimle, çok heyecanlı, Godot için ogg olarak söyle
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, araçları ve kurulu dosyaları kontrol eder |
| `setup` | Planı gösterir ve onayla kurar |
| `clone` | Metni referans sesle okur |
| `codex-rule` | GPU erişimi için bir Codex kuralı yazdırır |

[Toplu JSON ve çıktı yolları](../references/troubleshooting.md#batch-files-and-output)

## Donanım

Python 3.9+ ile Linux x86-64; Windows’ta WSL2 Ubuntu üzerinden de çalışır. Varsayılan [audio.cpp](https://github.com/0xShug0/audio.cpp) motoru Vulkan ile tümleşik grafikte çalışır. macOS'ta (Apple Silicon veya Intel) audio.cpp Metal ile çalışır. IndexTTS Metal'de yavaştır: bir satır, konuşma süresinin yaklaşık iki katı sürer. [Derleme gereksinimleri, arka uçlar ve süreler](../references/hardware.md)

### Codex ve GPU

Codex GPU’nuzu göremiyorsa sandbox dışında çalıştırmayı onaylayın veya kalıcı bir kural yazdırın.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

[Kuralın nereye kaydedileceğine](../references/troubleshooting.md#gpu_not_visible) bakın.

## Yapamadıkları

- Yerleşik ses kullanmak veya yukarıdaki beş dil dışında konuşmak.
- Çince repliklerdeki İngilizce terimleri güvenilir şekilde telaffuz etmek. [Telaffuz düzeltmeleri](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Python motoruyla duyguyu veya süreyi kontrol etmek.

## Lisans

Skill [MIT](../LICENSE) lisanslıdır. Ağırlıkları bilibili Model Use License kapsamında ayrıca indirirsiniz. [Lisans özeti ve kaynak koşulları](../references/license.md)

## Yazarın diğer içerikleri

[Oyun geliştirme için yapay zekâ araçları](https://terryl.in/tr/blog)
