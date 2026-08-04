# Kling video prompting

Last verified: 2026-08-04

Official sources:

- [Kling text-to-video prompt guide](https://kling.ai/quickstart/text-to-video-prompt-guide)
- [Kling Video 3.0 model guide](https://app.klingai.com/global/quickstart/klingai-video-3-model-user-guide)

## Core formula

Kling's official text-to-video guide organizes a prompt as:

`subject and description + subject movement + scene and description + optional camera language + lighting + atmosphere`

Use direct movement that fits the selected duration. Describe foreground and background without crowding the scene. Treat shot size, viewpoint, depth of field, and lens character as camera language; keep product motion-control settings separate when the interface exposes them.

## Model differences

Kling interfaces expose multiple generations and modes. The official Video 3.0 guide documents expanded multi-shot, subject-consistency, native-audio, and reference workflows compared with older variants. Verify the chosen model and available controls before adding multi-shot syntax, native dialogue, start/end frames, or element references.

## Portable template

```text
[Shot size and viewpoint]. [Subject with stable appearance] [one primary movement] in [scene with foreground and background].
The camera [single coherent move], while [secondary environmental motion].
Lighting: [source and quality]. Atmosphere: [mood expressed through visible and audible details].
End with [clear final state].
Audio: [dialogue, ambience, effects, or silence if supported].
Keep [identity, wardrobe, object count, direction] consistent. No [unwanted elements].
```

If the result loses the subject, shorten the action before adding more appearance adjectives. If motion is weak, simplify the scene and make the verb, path, and end state more explicit.
