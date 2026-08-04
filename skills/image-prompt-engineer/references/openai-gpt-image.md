# GPT Image and ChatGPT images

Last verified: 2026-08-04

Official sources:

- [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- [GPT Image models prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)
- [GPT Image 2 model](https://developers.openai.com/api/docs/models/gpt-image-2)

## Current target

Use `gpt-image-2` when the selected OpenAI surface exposes it. Product interfaces may choose a model automatically, so omit the API model ID in ChatGPT-only instructions unless the user can select it.

## Prompt structure

For generation, describe the background or scene, main subject, key details, and constraints in a readable order. Include intended use, medium, composition, materials, lighting, and exact text when relevant.

For editing:

1. State what must change.
2. Lock identity, geometry, pose, framing, and other protected details explicitly.
3. Match perspective, scale, lighting, shadows, and color temperature when compositing.
4. End with a narrow instruction to keep every other aspect unchanged.

For in-image typography, quote the exact copy, require verbatim rendering with no extra characters, and specify placement, font category, hierarchy, and contrast. Inspect the result; do not treat generated text as production typesetting without review.

## Separate settings

Keep supported controls such as size, quality, background behavior, and input fidelity outside the prose prompt. Check the current API guide because available values differ by model and endpoint.

## Edit template

```text
Edit the supplied base image.

Change only:
- [single modification]

Preserve exactly:
- [identity and geometry]
- [camera, framing, and layout]
- [protected text or product details]

Integrate the change with matching perspective, scale, lighting, color temperature, and contact shadows.
Do not add text, logos, accessories, watermarks, or unrelated elements. Keep every other aspect unchanged.
```
