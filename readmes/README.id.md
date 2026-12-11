# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex untuk kloning suara secara lokal dengan IndexTTS-2.5 dari bilibili IndexTeam.

## Artikel terkait

- Uji model: [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Fitur

- Membacakan dialog dalam bahasa Mandarin, Inggris, Jepang, Spanyol, atau Arab.
- Mengatur emosi dari sebuah kalimat.
- Memproses dialog sekaligus dan mencatat seed agar take bisa diulang.
- Mengekspor WAV dan MP3 secara default, dengan OGG dan pratinjau HTML opsional.

## Instalasi

Untuk Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

Untuk Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

Atau minta agent Anda untuk memasangnya.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

Untuk pemasangan khusus proyek, clone ke `.claude/skills/indextts2-tts` atau `.agents/skills/indextts2-tts` di dalam proyek. Mulai ulang agent jika skill tidak muncul.

## Penggunaan

Mulai dengan `doctor`. Tinjau rencana `setup` sebelum menyetujui pemasangan. Gunakan rekaman yang berhak Anda gunakan.

Untuk Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

Di Codex, ketik `$` sebagai ganti `/` atau pilih skill lewat `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### Atau cukup katakan

```text
Kloning suara saya dari me.wav dan ucapkan "Build-nya hijau, rilis sekarang."
Bacakan sepuluh dialog ini dengan suara saya di IndexTTS, masing-masing 3 versi
Ucapkan "Akhirnya kita rilis!" dengan suara saya, sangat bersemangat, dalam ogg untuk Godot
```

| Subperintah | Fungsinya |
|---|---|
| `doctor` | Memeriksa sistem, alat, dan file yang terpasang |
| `setup` | Menampilkan rencana dan memasang dengan persetujuan Anda |
| `clone` | Membacakan teks dengan suara referensi |
| `codex-rule` | Mencetak aturan Codex untuk akses GPU |

[JSON batch dan path output](../references/troubleshooting.md#batch-files-and-output)

## Perangkat keras

Linux x86-64 dengan Python 3.9+, termasuk Windows melalui WSL2 Ubuntu. Mesin default [audio.cpp](https://github.com/0xShug0/audio.cpp) berjalan di grafis terintegrasi dengan Vulkan. Di macOS (Apple Silicon atau Intel), audio.cpp berjalan dengan Metal. IndexTTS lambat di Metal: satu baris butuh sekitar dua kali durasi ucapannya. [Kebutuhan build, backend, dan waktu proses](../references/hardware.md)

### Codex dan GPU

Jika Codex tidak melihat GPU Anda, setujui eksekusi di luar sandbox atau cetak aturan permanen.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

Lihat [tempat menyimpan aturan](../references/troubleshooting.md#gpu_not_visible).

## Yang tidak bisa dilakukan

- Memakai suara bawaan atau berbicara dalam bahasa selain lima bahasa di atas.
- Melafalkan istilah bahasa Inggris dalam dialog Mandarin dengan andal. [Perbaikan pelafalan](../references/text-and-languages.md#english-words-inside-chinese-lines)
- Mengatur emosi atau durasi dengan mesin Python.

## Lisensi

Skill ini berlisensi [MIT](../LICENSE). Bobot model diunduh terpisah di bawah bilibili Model Use License. [Ringkasan lisensi dan ketentuan upstream](../references/license.md)

## Lainnya dari penulis

[Alat AI untuk pengembangan game](https://terryl.in/id/blog)
