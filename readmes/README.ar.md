# indextts2-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex لاستنساخ الصوت محليًا باستخدام IndexTTS-2.5 من bilibili IndexTeam.

## مقالات ذات صلة

- تجربة النموذج: [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) ⭐ | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## ما الذي يفعله

- يقرأ الجمل بالصينية أو الإنجليزية أو اليابانية أو الإسبانية أو العربية.
- يضبط المشاعر انطلاقًا من جملة.
- يعالج الجمل دفعة واحدة ويسجّل قيم seed لتتمكن من إعادة أي نسخة.
- يصدّر WAV وMP3 افتراضيًا، مع OGG ومعاينة HTML اختياريًا.

## التثبيت

لـ Claude Code

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.claude/skills/indextts2-tts
```

لـ Codex

```sh
git clone https://github.com/terrylinooo/indextts2-tts ~/.agents/skills/indextts2-tts
```

أو اطلب من الـ agent تثبيته.

```text
Install this skill: https://github.com/terrylinooo/indextts2-tts
```

للتثبيت داخل مشروع واحد فقط، انسخه بـ clone إلى `.claude/skills/indextts2-tts` أو `.agents/skills/indextts2-tts` داخل المشروع. أعد تشغيل الـ agent إذا لم يظهر الـ skill.

## الاستخدام

ابدأ بـ `doctor`. راجع خطة `setup` قبل الموافقة على التثبيت. استخدم تسجيلًا يحق لك استخدامه.

لـ Claude Code

```text
/indextts2-tts doctor
/indextts2-tts setup
/indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
/indextts2-tts clone me.wav "I waited all night and nobody came." sad, 3 versions
/indextts2-tts clone me.wav "Hola, ¿qué tal?" in Spanish
```

في Codex، اكتب `$` بدلًا من `/` أو اختر الـ skill من `/skills`.

```text
$indextts2-tts doctor
$indextts2-tts setup
$indextts2-tts clone me.wav "Welcome back, commander. The reactor is stable."
```

### أو قلها ببساطة

```text
استنسخ صوتي من me.wav وقل "البناء ناجح، لننشره."
اقرأ هذه الجمل العشر بصوتي باستخدام IndexTTS، 3 نسخ لكل جملة
قل "أطلقناه أخيرًا!" بصوتي، بحماس شديد، بصيغة ogg لـ Godot
```

| الأمر الفرعي | ما الذي يفعله |
|---|---|
| `doctor` | يفحص النظام والأدوات والملفات المثبتة |
| `setup` | يعرض الخطة ويثبّت بعد موافقتك |
| `clone` | يقرأ النص بالصوت المرجعي |
| `codex-rule` | يطبع قاعدة Codex للوصول إلى الـ GPU |

[ملفات JSON الدفعية ومسارات الإخراج](../references/troubleshooting.md#batch-files-and-output)

## العتاد

Linux بمعمارية x86-64 مع Python 3.9+، بما في ذلك Windows عبر WSL2 Ubuntu. يعمل محرك [audio.cpp](https://github.com/0xShug0/audio.cpp) الافتراضي على الرسوميات المدمجة عبر Vulkan. على macOS (Apple Silicon أو Intel) يعمل audio.cpp عبر Metal. IndexTTS بطيء على Metal: يستغرق السطر نحو ضعف مدته المنطوقة. [متطلبات البناء والواجهات الخلفية والأزمنة](../references/hardware.md)

### Codex والـ GPU

إذا لم يرَ Codex الـ GPU لديك، فوافق على التشغيل خارج الـ sandbox أو اطبع قاعدة دائمة.

```sh
python3 ~/.agents/skills/indextts2-tts/scripts/indextts2_tts.py codex-rule
```

راجع [مكان حفظ القاعدة](../references/troubleshooting.md#gpu_not_visible).

## ما لا يستطيع فعله

- استخدام أصوات مدمجة أو التحدث بلغات غير اللغات الخمس المذكورة أعلاه.
- نطق المصطلحات الإنجليزية داخل الجمل الصينية بشكل موثوق. [إصلاح النطق](../references/text-and-languages.md#english-words-inside-chinese-lines)
- التحكم في المشاعر أو المدة باستخدام محرك Python.

## الترخيص

الـ skill مرخّص بموجب [MIT](../LICENSE). تُنزَّل الأوزان بشكل منفصل بموجب bilibili Model Use License. [ملخص الترخيص والشروط الأصلية](../references/license.md)

## المزيد من المؤلف

[أدوات ذكاء اصطناعي لتطوير الألعاب](https://terryl.in/ar/blog)
