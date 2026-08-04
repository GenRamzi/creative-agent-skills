# Seedance 2.0 and 2.5

Last verified: 2026-08-04

Official sources:

- [Dreamina Seedance 2.0 series prompt guide](https://docs.byteplus.com/en/docs/ModelArk/2222480)
- [Introducing Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)

## Availability first

Seedance 2.5 was officially launched by ByteDance on 2026-07-31 for named consumer surfaces, with BytePlus ModelArk API access described as coming soon at publication. Verify whether the user is working in Jimeng, Doubao, BytePlus, or a third-party interface; controls and reference limits may differ.

## Seedance 2.0 approach

Use the official BytePlus prompt guide for the specific 2.0 series variant exposed in ModelArk. Build a clear scene with subject, action, camera, environment, visual treatment, reference mapping, and audio direction. Do not copy parameters from an unofficial gateway.

## Seedance 2.5 approach

The official launch material documents long-form, multi-shot audiovisual generation, multi-round extension, multimodal references, and timestamp-level editing. It also demonstrates explicit reference labels such as `@Image 1` and `@Video 1`.

For a complex reference job:

1. Assign every image, video, audio clip, or clay render a single primary role.
2. State global aspect ratio, visual treatment, and continuity rules once.
3. Divide the duration into feasible time ranges.
4. For each range, define action, camera, subject placement, and transition.
5. State the final pose, frame, or audio resolution.

Do not automatically use the maximum documented number of references. More inputs increase ambiguity unless each one has a clear job.

## Timed template

```text
[Aspect ratio], [visual medium and overall look].

Reference map:
- @Image 1: main subject identity and wardrobe.
- @Image 2: environment and spatial layout.
- @Video 1: camera movement only.
- @Audio 1: rhythm and ambience only.

0–5s: [starting frame, action, camera].
5–12s: [development and transition].
12–20s: [resolution and final frame].

Keep the subject's face, body proportions, wardrobe, props, and voice consistent across all shots. Maintain screen direction and light continuity. Do not add captions, logos, extra characters, or unrelated music.
```

Treat timing as a control target, not a guarantee. Inspect generated continuity and re-edit the smallest failing interval.
