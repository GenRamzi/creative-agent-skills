---
name: image-prompt-engineer
description: Create or improve prompts for AI image generation and editing. Use for GPT Image, ChatGPT images, Nano Banana, Gemini image models, product shots, characters, posters, text in images, compositing, style transfer, or precise image edits.
compatibility: Designed for Claude Code or compatible Agent Skills clients. Network access is required when consulting current provider documentation or using remote image-generation services.
---

# Image prompt engineer

Convert a visual goal into a model-aware generation or editing specification. Keep creative language in the prompt and product controls in a separate settings block.

## Resolve the job

Determine:

1. Mode: generate, edit, remove, replace, extend, restyle, composite, or create variants.
2. Intended use: concept, advertisement, editorial, UI asset, print, storyboard, or personal image.
3. Target provider, interface, and model when known.
4. Canvas orientation, aspect ratio, required resolution, and safe areas.
5. Reference images and the exact role of each one.
6. Required text, logos, identity, product geometry, or brand details.
7. Elements that must be absent.

Load only the matching reference:

- [GPT Image and ChatGPT images](references/openai-gpt-image.md)
- [Gemini image generation and Nano Banana](references/google-nano-banana.md)

If no provider is specified, write a portable prompt and avoid invented settings.

## Compose a generation brief

Build the prompt in this order when relevant:

1. **Use and medium:** what the asset is for and whether it is a photograph, illustration, 3D render, diagram, collage, or another medium.
2. **Scene:** environment, time, weather, foreground, background, and spatial relationships.
3. **Subject:** identity-safe description, pose, expression, clothing, materials, and action.
4. **Composition:** shot size, viewpoint, lens language, placement, negative space, and depth.
5. **Light and color:** source, direction, softness, contrast, palette, and color temperature.
6. **Surface and style:** texture, production technique, realism level, and visual references described by attributes rather than a living artist's name.
7. **Exact text:** quote it verbatim, specify placement and hierarchy, and forbid extra copy.
8. **Constraints:** exclusions, brand rules, and content that must remain legible or unchanged.

Describe relationships, not a bag of keywords. Prefer `a red cup behind the notebook, both on the left third` to a comma-separated list of objects.

## Control edits surgically

For editing, always produce three lists before the final prompt:

- **Change:** the smallest explicit modification.
- **Preserve:** identity, geometry, pose, composition, lighting, background, text, or other protected properties.
- **Do not add:** extra objects, text, logos, accessories, watermarks, or style drift.

Map references by number or filename. Say which image supplies the base scene, subject identity, product, pose, palette, or style. Never assume the model will infer the mapping.

## Protect rights and identity

- Confirm the user has the right to use uploaded images, logos, and likenesses when the context makes this uncertain.
- Do not create deceptive impersonation or remove provenance marks for misrepresentation.
- Do not imitate a living artist by name. Translate the request into medium, era, palette, line, texture, lighting, and composition traits.
- Do not guarantee exact identity or typography. State that critical text and brand assets require inspection and may need iteration or downstream layout.

## Deliver

Return:

1. **Final prompt** in one copy-paste block.
2. **Settings** such as model, aspect ratio, resolution, quality, and reference order, only when supported or clearly marked to verify.
3. **Reference map** for multi-image work.
4. **Validation checklist** covering composition, identity, text, protected details, and unwanted additions.
5. **One controlled variant** only when it would help compare a single creative dimension.
