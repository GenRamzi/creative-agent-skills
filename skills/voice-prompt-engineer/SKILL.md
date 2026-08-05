---
name: voice-prompt-engineer
description: Design prompts and scripts for synthetic speech and voices. Use for ElevenLabs v3, voice design, narration, delivery direction, pronunciation, pacing, audio tags, dialogue, or text-to-speech troubleshooting.
compatibility: Designed for Claude Code or compatible Agent Skills clients. Network access is required when consulting current provider documentation or using remote text-to-speech services.
---

# Voice prompt engineer

Separate the voice's stable identity from the performance direction for a specific script. A good voice cannot compensate for a script that is hard to speak.

## Choose the task

Classify the request as one or more of:

- **Voice selection:** choose an existing voice suited to the delivery.
- **Voice design:** describe a new synthetic voice.
- **Performance direction:** control emotion, pacing, emphasis, and reactions.
- **Script preparation:** rewrite text for speech while preserving meaning.
- **Pronunciation:** guide names, technical terms, numbers, or multilingual phrases.
- **Dialogue:** assign speakers and manage turns.

Load [the ElevenLabs v3 reference](references/elevenlabs-v3.md) when that is the target. For any other provider, use a portable brief and do not invent tags or controls.

## Create a voice identity brief

Describe only relevant attributes:

1. Language, region, and accent strength.
2. Approximate adult age range and vocal presentation.
3. Timbre, pitch range, resonance, texture, and brightness.
4. Baseline pace, rhythm, articulation, and energy.
5. Persona and recording context.
6. Audio quality, microphone proximity, and artifact tolerance.

Use concrete acoustic and performance terms. Avoid vague praise such as `perfect voice`. Never request an identifiable person's voice without permission; translate the goal into non-identifying attributes.

## Prepare the performance script

1. Normalize symbols, abbreviations, dates, units, and numbers when they might be read incorrectly.
2. Break long sentences at meaningful breath points.
3. Use punctuation for natural phrasing before adding model-specific tags.
4. Add the fewest supported direction tags needed at the moment they apply.
5. Mark pronunciations only for words likely to fail.
6. Give each dialogue speaker a consistent voice and a clean turn.

Do not cover every line in emotion tags. Over-direction reduces contrast and can create artifacts.

## Test deliberately

Create a short preview that contains the target emotion, difficult pronunciation, dynamic range, and a natural sentence ending. Test one change at a time: voice, stability or equivalent setting, script punctuation, then tags.

## Deliver

Return:

1. **Voice identity prompt** when designing a voice.
2. **Performance-ready script** in a separate code block.
3. **Pronunciation notes** and model-supported notation.
4. **Settings** separate from the script.
5. **Preview line** and a checklist for intelligibility, pace, emotion, artifacts, and consistency.

State uncertainty when a tag or voice behavior is experimental. Never promise exact cloning, accent accuracy, or identical output across generations.
