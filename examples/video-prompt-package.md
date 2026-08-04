# Video prompt package

## Brief interpretation

Create one restrained eight-second product shot for a reusable insulated bottle. The goal is premium material detail, not a multi-shot advertisement. Assumption: the selected video interface supports a single text-to-video clip and exposes duration and aspect ratio as separate controls.

## Final prompt

```text
One continuous product-film shot on a matte charcoal studio surface. A reusable stainless-steel bottle stands upright at frame center, already covered with small cold condensation droplets. Soft morning light enters from screen left and creates one clean highlight along the bottle's curved edge.

During the shot, the camera performs one slow, stable 25-centimeter lateral slide from left to right while keeping the bottle centered. Nothing else moves. The action begins immediately, remains smooth and physically plausible, and ends with the logo-free front surface facing the camera in the same upright position.

Premium restrained commercial cinematography, realistic brushed metal, controlled reflections, shallow but sufficient depth of field, no cuts, no speed ramp, no handheld shake, no floating droplets, no changing bottle shape, no added hands, no text, no logo, no label, no extra props, no music, no dialogue. Only quiet studio room tone and one subtle surface creak.
```

## Platform settings

| Setting | Value |
| --- | --- |
| Mode | Text-to-video |
| Duration | 8 seconds, if exposed by the selected interface |
| Aspect ratio | 16:9 |
| Shot count | One continuous shot |
| Native audio | Quiet room tone only, if supported |

Verify the exact model name, duration choices, resolution, and audio controls in the selected product surface.

## Continuity ledger

- Subject: one upright unbranded stainless-steel bottle.
- Surface: matte charcoal, unchanged throughout.
- Lighting: soft key from screen left; no color or direction shift.
- Camera: stable left-to-right lateral slide only.
- End state: bottle remains centered, upright, and unchanged.

## Hard constraints

- One bottle and no other objects.
- No internal cuts or camera shake.
- No text, branding, hands, pouring, cap movement, or shape change.
- Do not simulate unavailable controls as prose guarantees.

## Validation checklist

- [ ] Exactly one primary camera action occurs.
- [ ] Bottle identity, material, scale, and orientation remain stable.
- [ ] Reflections follow the light and camera movement naturally.
- [ ] No unexpected text, label, hand, or extra prop appears.
- [ ] Audio is absent or limited to the requested ambience.

## Fallback

If the lateral move causes shape drift, replace it with a locked camera and a slow light sweep while keeping every other property unchanged.
