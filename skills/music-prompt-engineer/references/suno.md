# Suno prompting

Last verified: 2026-08-04

Official sources:

- [Make a song in Simple Mode](https://help.suno.com/en/articles/2462273)
- [Use your own lyrics in Custom Mode](https://help.suno.com/en/articles/2415873)
- [Exclude elements of a song](https://help.suno.com/en/articles/3161921)

## Select a mode

Use Simple Mode for a concise description of the desired song. The official guide suggests that the description may combine genre, theme, instrumentation, and structure.

Use Custom Mode when the workflow needs separate lyrics, style direction, instrumental selection, or advanced options. Product fields and model versions change, so describe the content for the fields visible to the user rather than assuming a hidden parameter.

## Field strategy

### Style

Combine a small set of compatible attributes:

```text
[genre and era], [tempo feel and groove], [core instruments], [vocal presentation],
[production texture], [emotional arc], [arrangement highlight]
```

### Lyrics

Use clear section labels such as `[Verse]`, `[Chorus]`, and `[Bridge]` when the current interface accepts them. Put narrative, imagery, and singable lines in the lyrics field rather than overloading the style field.

### Exclude

Suno documents a separate Exclude control under advanced options. Put unwanted instruments, styles, or voice traits there when available instead of phrasing the style prompt as a long list of negatives.

## Originality

Do not ask for a living artist's exact style or voice. Convert references to general musical characteristics. Do not reproduce supplied copyrighted lyrics beyond what the user has the right to transform; create new wording, melody direction, and imagery.

## Compact example shape

```text
Style: warm alternative soul, relaxed mid-tempo pocket, brushed drums, round electric bass,
muted guitar and soft organ, intimate low-register lead vocal, restrained verses that open into a wide final chorus,
analog room texture, hopeful without becoming triumphant

Exclude: trap hi-hats, arena-rock guitars, children's choir, spoken intro
```

Treat the first generation as a composition test. Evaluate hook, section contrast, lyric stress, vocal fit, and mix separately before revising the prompt.
