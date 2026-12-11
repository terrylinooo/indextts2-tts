# Text, languages and emotion

Test results use audio.cpp Q8 GGUF unless specified.

## Chinese conversion

OpenCC `t2s` converts Chinese lines and emotion text to Simplified without changing wording. Japanese lines keep their kanji. Keep conversion on. With `--no-t2s`, only 2 of 20 mixed Chinese-English lines were fully correct, versus 12 after conversion. Misreads included 週末 → 舒默, 帶著相機 → 看住香氣 and 打開 → 打壞.

## English words inside Chinese lines

In Simplified lines, Sprint, cold start, Godot, Midjourney, SEO and 匯出 were misread. The Python engine misread CLI and deploy in all 3 mixed lines × 3 seeds. Try a different seed or phonetic spelling.

`<text|pronunciation>` accepts pinyin, CMU phonemes or kana. Try one line first. On Python, `<React|R IY0 . AE1 K T>` made React sound worse.

## Languages

audio.cpp infers Chinese or English when the language is omitted. The Python engine defaults to mixed Chinese-English (`lang="zhen"`).

A native English reference yielded 7 of 7 correct English lines. Japanese and Spanish native-language lines were mostly correct. Japanese lines misread Claude Code, CLI and agent. Arabic had the most unclear words, even on native-language lines.

## Emotion

Example: `--emotion "我好难过，心情很低落，快要哭出来了。"`. Happy came through clearly, while a classifier rated the sad line calm. Intensify the wording or adjust `--emotion-alpha`.

## Checking

For batches, transcribe and compare in Simplified after removing spaces and punctuation and lowercasing English.

```sh
whisper <file>.mp3 --model large-v3 --language zh --output_format txt
```

Listen where the text differs. Whisper can hear Claude as Cloud or sprint as Spring. Retry misread lines with a different seed. Ask the user to judge the voice match.
