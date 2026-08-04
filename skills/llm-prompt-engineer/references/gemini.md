# Gemini prompting reference

Last verified: 2026-08-04

Official source: [Gemini prompt design strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)

## Apply these adaptations

- Give clear, specific instructions and state constraints on both input handling and output.
- Use consistent Markdown headings or XML-style delimiters to separate role, context, task, constraints, and output format.
- Put critical behavioral rules, role definitions, and output requirements in the system instruction or at the beginning.
- For long context, provide the context first and place the specific task at the end, joined by a clear transition.
- Reference every image, audio clip, video, or document explicitly in multimodal requests.
- Add specific and varied few-shot examples for formatting, phrasing, scope, and boundary cases.
- Break complex workflows into components or chained prompts when a single prompt becomes hard to evaluate.
- Prefer native structured output for complex JSON schemas.

## Parameter caution

Available controls differ by model. Keep defaults unless testing shows a reason to change them, and verify the selected model's current documentation before recommending temperature, top-p, top-k, or stop sequences.

## Recommended layout

```text
<role>...</role>
<constraints>
1. ...
2. ...
</constraints>
<context>{{CONTEXT}}</context>
<task>{{TASK}}</task>
<output_format>...</output_format>
```

For a large context block, move `<task>` and `<output_format>` after the block so the final instruction is close to generation time.
