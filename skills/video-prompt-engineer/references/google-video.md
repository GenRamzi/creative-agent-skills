# Gemini Omni Flash and Veo 3.1

Last verified: 2026-08-04

Official sources:

- [Video generation in the Gemini API](https://ai.google.dev/gemini-api/docs/video)
- [Gemini Omni Flash guide](https://ai.google.dev/gemini-api/docs/omni)
- [Veo 3.1 guide and prompt guide](https://ai.google.dev/gemini-api/docs/veo)

## Choose the workflow

The current Gemini API overview recommends Gemini Omni Flash as the default for coherent, multimodal, conversational video work. Use Veo 3.1 when the workflow needs documented Veo features such as video extension, first-and-last-frame control, or compatibility with an existing Veo pipeline.

### Gemini Omni Flash

- Use `single continuous shot`, `single unbroken scene`, and `no scene cuts` when one shot is mandatory; otherwise the model may create multiple shots.
- Put exclusions such as `No dialogue` or `No extra sound effects` in the regular prompt; the current API does not expose a separate negative-prompt control.
- Keep video edits simple. Name the single change and add `Keep everything else the same`.
- The preview model ID shown in current API examples is `gemini-omni-flash-preview`; verify it before production.
- Current limitations include no video extension, interpolation, voice editing, reliable multi-video reasoning, or uploaded audio reference in the documented API. Recheck the official page because preview limitations can change.

### Veo 3.1

The official prompt guide recommends:

1. Subject.
2. Action.
3. Style.
4. Optional camera position and movement.
5. Optional composition and shot size.
6. Optional focus and lens effects.
7. Optional ambience, color, and light.

Prompt dialogue in quotation marks. Describe sound effects and ambient noise explicitly. The current guide documents eight-second video generation with native audio and specific controls for portrait/landscape, extension, first/last frames, and up to three reference images; confirm the selected model variant and settings in the active interface.

## Prompt skeleton

```text
[Shot and style]. [Subject with stable identifying details] begins [starting state] in [environment].
[Primary action that fits the duration]. The camera [position and one coherent movement], ending on [end state].
Lighting: [source, direction, color, atmosphere].
Audio: [ambience and effects]. Dialogue: "[exact line]".
Preserve [identity, wardrobe, props, geography]. No [cuts, extra people, text, or unwanted audio].
```
