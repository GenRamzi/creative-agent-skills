# Image edit package

## Brief interpretation

Edit an existing café product photograph by changing only the mug color from white to deep forest green. Preserve the photographed product, composition, lighting, shadows, reflections, background, and camera perspective.

## Final edit prompt

```text
Change only the ceramic mug's exterior color from white to a deep forest green with a natural glossy glaze.

Keep the mug's exact shape, handle position, rim thickness, scale, placement, perspective, highlights, reflections, contact shadow, and all printed or embossed details unchanged. Preserve the wooden table, coffee surface, background window, plants, depth of field, lighting direction, color temperature, crop, and every other object exactly as they are.

Do not add or remove objects. Do not alter the coffee, steam, handle geometry, shadows, background, framing, or image style. Do not add text, logos, patterns, accessories, watermarks, or decorative elements.
```

## Protected properties

- Mug identity, geometry, handle, rim, and placement.
- Existing marks or surface details.
- Coffee appearance and steam.
- Camera angle, crop, focal depth, and perspective.
- Window light, highlights, reflections, and contact shadow.
- Every background object.

## Allowed change

- Mug exterior glaze color only: white → deep forest green.

## Reference map

| Input | Role |
| --- | --- |
| Original café photograph | Composition, object identity, lighting, and all protected details |
| Optional green swatch | Target hue only; it must not control texture or lighting |

## Validation checklist

- [ ] The same mug remains in the same position and perspective.
- [ ] Only the exterior glaze color changed.
- [ ] Highlights and shadows remain physically consistent.
- [ ] No logo, pattern, text, object, or background change was introduced.

## Controlled fallback

If the first edit changes geometry, remove the optional color reference and specify the target as `deep forest green, approximately #0F4D3A` while keeping the protected-properties block unchanged.
