# ElevenLabs v3

Last verified: 2026-08-04

Official sources:

- [ElevenLabs text-to-speech best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- [ElevenLabs Voice Design guide](https://elevenlabs.io/docs/eleven-creative/voices/voice-design)

## Model behavior

The API model ID documented for Eleven v3 is `eleven_v3`. Verify that the selected product surface exposes v3 before using its notation.

### Voice choice

Choose a base voice already capable of the intended delivery. A directional tag cannot reliably turn a narrowly trained whisper into a convincing shout. For Voice Design, specify language and accent, adult age range, vocal presentation, tone or timbre, pace, emotion, persona, and audio quality.

### Delivery

Eleven v3 does not support SSML break tags. Control pauses and pacing with punctuation, ellipses, text structure, and supported natural-language audio tags. Capitalization can add emphasis but should be used sparingly.

Audio tags appear in square brackets at the point they apply. Documented examples cover reactions and directions such as whispering, laughing, sighing, curiosity, excitement, and sound events. Tags are natural-language directions rather than a guaranteed fixed enum, and effectiveness depends on the chosen voice.

### Pronunciation

The current v3 guide documents IPA transcription wrapped in forward slashes. Use it only when the transcription is known, then test the actual generation. Pronunciation remains probabilistic.

## Output template

Voice Design prompt:

```text
Native [language], [accent and strength]. Adult [vocal presentation], approximately [age range].
[Timbre, pitch, resonance, and texture]. [Baseline pace, rhythm, articulation, and energy].
Persona: [role and emotional baseline]. Recording: [microphone proximity and audio quality].
```

Performance script:

```text
[quietly] [Opening line with natural punctuation.]

[Shift in emotion only where needed] [Next line...]
```

Keep stability or equivalent product controls in settings, not inside the spoken text. Test experimental tags before production and remove any that introduce unintended sounds.
