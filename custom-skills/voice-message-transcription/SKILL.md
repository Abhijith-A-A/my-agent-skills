---
name: voice-message-transcription
description: "Transcribe voice notes and audio attachments locally."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [audio, transcription, voice-notes, media]
---

# Voice message transcription

## When to Use

- A voice message or audio file arrives as an attachment with no transcript.
- A returned transcript is garbled, truncated, or obviously misread a name or word.

When an audio attachment (WhatsApp/Signal/Telegram voice note, .m4a/.ogg/.mp3) arrives
with no transcript, the turn is blocked until you read it. Do it locally, offline,
and get the text before you answer anything about content.

## Procedure

1. **Probe the file first** with `ffprobe` (duration, codec, sample rate, channels).
   If ffmpeg is missing, install it before anything else — every later step depends
   on a 16 kHz mono WAV.
2. **Decode to 16 kHz mono PCM WAV** (Whisper wants that; a raw AAC/m4a path either
   needs an extra decode lib or fails):

   ```bash
   ffmpeg -y -v error -i "voice.m4a" -ar 16000 -ac 1 vm.wav
   ```
3. **Transcribe with faster-whisper** (local, no API cost, no upload):

   ```python
   import numpy as np, wave
   w = wave.open("vm.wav", "rb")
   audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768.0
   from faster_whisper import WhisperModel
   m = WhisperModel("medium", device="cpu", compute_type="int8")
   segs, info = m.transcribe(audio, language="en", beam_size=5,
                            temperature=0.0, condition_on_previous_text=False)
   print(" ".join(s.text.strip() for s in segs))
   ```
   Model size: `base` for a 5–10 s quick read, `small` when the first pass is
   uncertain, `medium` when the wording matters (someone asking you to act on it).
   Model download happens on first use.

## Pitfalls

- **Pass raw samples, not a file path, to `transcribe`.** Some installed versions
  of the audio decode helper call an `av.open()` keyword their own av build does
  not accept, so the file-path call dies before transcription. Loading the WAV
  yourself with the `wave` module and passing the numpy array sidesteps it.
- **Pass a concrete language code, not `"auto"`.** On recent faster-whisper builds
  `"auto"` raises `ValueError` in the tokenizer instead of detecting. Detect the
  language with a short `language=None`/probe run, then transcribe with that code.
- **One pass is not a transcript.** Re-run with `temperature=0.0` and
  `condition_on_previous_text=False`, and try the next model size, before you tell
  the user the audio is unclear. Short voice notes are exactly where a single
  greedy pass drops a clause or turns a name into a plausible wrong word.
- **Report the uncertainty honestly.** If two sizes disagree on one word, quote the
  reading you are most confident in and flag the word, rather than presenting one
  guess as the message. For very short clips (under ~10 s), say the length — the
  user can then tell you if it sounds like a different recording.
- **Do not answer around the transcript.** If the note asks you to do something, the
  content must be nailed down first; guessing from the first clause leads to the
  wrong action.
