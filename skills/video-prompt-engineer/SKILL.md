---
name: video-prompt-engineer
description: Create or improve prompts for AI video generation and editing. Use for Gemini Omni Flash, Veo, Seedance, Kling, text-to-video, image-to-video, reference video, shot plans, camera motion, continuity, native audio, or video edits.
compatibility: Designed for Claude Code or compatible Agent Skills clients. Network access is required when consulting current provider documentation or using remote video-generation services.
---

# Video prompt engineer

Translate a creative brief into a feasible shot and audio plan for the selected video model. Prefer controllable action and continuity over adjective-heavy spectacle.

## Resolve the production surface

Identify:

- Provider, model, interface, region, and available generation mode.
- Text-to-video, image-to-video, reference-to-video, first/last frame, extend, or edit.
- Duration, aspect ratio, resolution, frame inputs, and reference limits exposed by the product.
- Single continuous shot, multi-shot sequence, or separate clips for editing downstream.
- Native audio needs: ambience, effects, dialogue, music, or silence.

Load only the matching provider reference:

- [Gemini Omni Flash and Veo 3.1](references/google-video.md)
- [Seedance 2.0 and 2.5](references/seedance.md)
- [Kling](references/kling.md)

Do not assume that a feature available in one model exists in another. Keep product settings outside the creative prompt.

## Design the shot

For each shot, specify:

1. **Starting state:** subject identity, pose, location, key props, and spatial layout.
2. **Action:** one physically legible primary action and any necessary reaction.
3. **Environment:** foreground, background, time, weather, and moving elements.
4. **Camera:** shot size, height, angle, lens character, movement, and whether cuts are allowed.
5. **Look:** medium, realism, lighting, palette, texture, and motion character.
6. **End state:** where the subject and camera must arrive.
7. **Audio:** dialogue in quotes, ambience, effects, music direction, and intentional silence.
8. **Constraints:** identity, wardrobe, prop count, text, anatomy, continuity, and exclusions.

Fit the action to the duration. Split a crowded brief into multiple shots or clips rather than compressing unrelated actions into a few seconds.

## Build continuity

Create a continuity ledger for multi-shot work:

- Stable subject description and reference mapping.
- Wardrobe, props, handedness, time of day, and light direction.
- Geography: entrances, exits, eyelines, and screen direction.
- Start and end states for every clip.
- Audio bed and transition points.

For reference inputs, assign each item a job: identity, environment, motion, camera path, audio, first frame, or last frame. Do not ask one reference to control everything unless that is intentional.

## Write edits narrowly

For an edit, state the target interval when supported, the single change, and the protected properties. Use language such as `Change only the camera move; keep subjects, actions, timing, style, and audio unchanged.` Do not claim timestamp control on a model that does not document it.

## Safety and rights

- Use only likenesses, voices, footage, and music the user has the right to use.
- Do not plan deceptive impersonation, non-consensual intimate content, or removal of provenance for deception.
- Replace requests for copyrighted characters or a living creator's exact style with original character and style attributes.
- Flag stunts, medical demonstrations, or hazardous actions that could be mistaken for real instructions.

## Deliver

Return:

1. **Feasibility note and assumptions.**
2. **Final prompt** in one copy-paste block, or one block per clip.
3. **Platform settings** with unsupported or uncertain controls clearly marked.
4. **Reference map and continuity ledger** when inputs or multiple shots are involved.
5. **Validation checklist** for identity, action, camera, continuity, audio, text, and unwanted artifacts.
6. **Fallback plan** that removes the least important complexity if the first result fails.
