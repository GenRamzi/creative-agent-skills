# Gemini image generation and Nano Banana

Last verified: 2026-08-04

Official source: [Nano Banana image generation guide](https://ai.google.dev/gemini-api/docs/image-generation)

## Current family

`Nano Banana` is Google's name for Gemini native image-generation capabilities, not one fixed model. The documented family currently includes:

- Nano Banana 2 Lite: `gemini-3.1-flash-lite-image`, optimized for speed and scale.
- Nano Banana 2: `gemini-3.1-flash-image`, the general-purpose default.
- Nano Banana Pro: `gemini-3-pro-image`, for complex professional work.
- Nano Banana: `gemini-2.5-flash-image`, the earlier generation.

Verify availability in the user's interface and region. Do not substitute a marketing nickname for an API model ID.

## Apply these adaptations

- Use conversational multi-turn editing when the surface preserves prior interaction state.
- Refer to every input image explicitly and assign its role.
- State the desired result as a coherent visual brief rather than disconnected keywords.
- For a precise edit, request one change at a time and state what must remain unchanged.
- Quote exact visible text and limit additional copy.
- Keep aspect ratio, resolution, model choice, and delivery controls in settings rather than burying them in the creative prompt.

All generated images include SynthID according to the official guide. Do not promise removal of provenance or watermarking.

## Multi-reference template

```text
Create [asset and intended use].

Reference mapping:
- Image 1: base composition and camera angle.
- Image 2: subject identity and clothing only.
- Image 3: color palette and material treatment only.

Scene: [environment and spatial relationships].
Subject and action: [description].
Composition: [framing, viewpoint, negative space].
Lighting and color: [direction, quality, palette].
Visible text, exactly once: "[COPY]".

Preserve [protected properties]. Do not add [unwanted elements].
```
