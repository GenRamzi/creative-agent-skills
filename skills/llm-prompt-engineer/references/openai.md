# OpenAI and ChatGPT prompting reference

Last verified: 2026-08-04

Official sources:

- [OpenAI prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OpenAI prompting overview](https://developers.openai.com/api/docs/guides/prompting)

## Apply these adaptations

- Put high-level behavior, tone, goals, and examples in the highest-authority instruction field available on the chosen surface.
- Use message roles or the API's `instructions` field to separate durable rules from user input.
- Keep repeated prompt content near the beginning when prompt caching is relevant.
- Use diverse few-shot input/output examples to teach a pattern; do not rely on examples that cover only the happy path.
- Supply relevant context and constrain which sources may support the answer.
- Use native structured outputs when the API exposes a schema feature; do not rely on prose alone for complex machine-consumed JSON.

## Production discipline

Generated output is non-deterministic. Pin a production application to an appropriate model snapshot when the product supports snapshots, and maintain tests or evals before changing a prompt or model version.

Treat prompt text as versioned application code:

- Give prompts stable names and owners.
- Store test fixtures with expected properties.
- Record the model and settings used for a baseline.
- Review prompt changes through the same process as code changes.

## Portable layout

```text
# Identity
[Only if a domain perspective is useful]

# Instructions
- [Behavior]
- [Decision rule]
- [Constraint]

# Context
<context>{{CONTEXT}}</context>

# Task
<task>{{TASK}}</task>

# Output
[Schema, format, audience, length]
```

Verify model names and parameters against the current model catalog rather than embedding a guessed identifier.
