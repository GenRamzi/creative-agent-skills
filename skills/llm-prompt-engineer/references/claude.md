# Claude prompting reference

Last verified: 2026-08-04

Official source: [Anthropic prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

## Apply these adaptations

- State the desired behavior, output, and constraints clearly and directly.
- Add relevant context and explain why a requirement matters when that improves generalization.
- Use numbered steps when order or completeness matters.
- Use a few well-crafted examples to steer format, tone, or structure.
- Use consistent XML tags or Markdown headings to separate instructions, context, examples, and input on complex prompts.
- Explicitly tell Claude to use tools or take actions. A request to `suggest` changes is not the same as authorization to implement them.
- Define success criteria and ask for source verification in research tasks.
- Keep progress reporting factual; do not request celebratory or unverifiable claims.

## Current compatibility caution

Model behavior differs across Claude generations. Do not copy model-specific migration advice into a general prompt without checking the selected model. In particular, recent Claude models may no longer accept a prefilled final assistant response; prefer an explicit output contract.

## Recommended layout

```text
<objective>...</objective>
<context>...</context>
<instructions>
1. ...
2. ...
</instructions>
<input>{{INPUT}}</input>
<output_format>...</output_format>
<success_criteria>...</success_criteria>
```

Tags are organizational aids, not magic tokens. Use names that match the content and avoid unnecessary nesting.
