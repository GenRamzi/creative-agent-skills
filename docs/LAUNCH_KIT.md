# Creative Agent Skills launch kit

Adapt each draft to the community and show one concrete result. Avoid identical cross-posts, unsupported performance claims, private prompts, copyrighted prompt collections, or claims that any writing is detector-proof.

## One-line description

A tested Claude Code plugin that turns creative briefs into production-ready prompt packages for writing, images, video, voice, music, and prompt evaluation.

## Short announcement

I released **Creative Agent Skills**, an open-source Claude Code plugin with focused skills for natural writing and provider-aware prompt engineering.

Instead of returning one adjective-heavy prompt, each workflow separates the final prompt from platform settings, reference mappings, protected properties, assumptions, constraints, validation checks, and fallback plans.

```text
/plugin marketplace add GenRamzi/creative-agent-skills
/plugin install creative-agent-skills@genramzi-creative-skills
/reload-plugins
```

The repository includes complete examples for writing revision, single-shot video, narrow image editing, voice direction, and prompt evaluation.

Repository: https://github.com/GenRamzi/creative-agent-skills

## Reddit draft

### Suggested title

I released a tested Claude Code plugin for production-ready creative prompts

### Post

I built Creative Agent Skills because creative prompt workflows often mix three different things into one paragraph: the actual creative direction, platform settings, and constraints that should remain stable.

The plugin contains focused skills for writing, LLM prompts, images, video, voice, music, and prompt evaluation. A typical result includes:

- a copy-paste prompt;
- settings kept outside the prose prompt;
- a reference map;
- protected properties and exclusions;
- a validation checklist;
- one controlled fallback when the first generation fails.

Provider-specific facts live in dated reference files, while the shared workflow remains provider-aware rather than provider-locked.

Installation:

```text
/plugin marketplace add GenRamzi/creative-agent-skills
/plugin install creative-agent-skills@genramzi-creative-skills
/reload-plugins
```

The repository has complete examples, tests, an English README, and an Arabic README. I would value reproducible failures, provider-documentation drift reports, and better evaluation cases.

## LinkedIn draft

I have released **Creative Agent Skills v0.1.0**, an open-source Claude Code plugin for structured creative production.

The project includes focused Agent Skills for natural writing, LLM prompt design, image generation and editing, video shot planning, voice direction, music briefs, and prompt evaluation. Each workflow separates creative instructions from product settings and adds assumptions, reference mappings, preservation rules, validation checks, and fallbacks.

The goal is not to collect “magic prompts.” It is to make creative prompting reviewable, reusable, and easier to update as providers change.

The first release includes automated validation, evaluation cases, dated official references, full examples, and documentation in English and Arabic.

## X / Bluesky thread

1. I released Creative Agent Skills, an open-source Claude Code plugin for writing, image, video, voice, music, and prompt evaluation.
2. Each skill returns more than a prompt: platform settings, references, hard constraints, preservation rules, validation checks, and a fallback.
3. Provider facts live in dated references so the core workflow stays reusable when models change.
4. Install from GitHub with the Claude Code plugin marketplace commands.
5. I am looking for reproducible failures, provider drift, and community evaluation cases.

## Demo video script: 60 seconds

### 0–8 seconds — Problem

Show a vague request: “Make an eight-second product video.” Explain that vague prompts usually mix creative direction, settings, and constraints.

### 8–18 seconds — Install

Show the three Claude Code installation commands.

### 18–35 seconds — Run one skill

Invoke `video-prompt-engineer` with one product, one action, one camera move, duration, aspect ratio, and audio requirement.

### 35–50 seconds — Reveal the package

Scroll through the final prompt, platform settings, continuity ledger, hard constraints, validation checklist, and fallback.

### 50–60 seconds — Call to action

Show the examples directory and ask viewers to test one workflow and report a reproducible failure or outdated provider reference.

## Dev.to / Hashnode article outline

### Working title

Why production-ready creative prompts need an output contract

### Sections

1. The limits of one-paragraph “magic prompts.”
2. Separating creative direction from platform controls.
3. Protecting identity, composition, audio, and continuity before editing.
4. Assigning each reference a specific job.
5. Designing one feasible action per video shot.
6. Adding validation and controlled fallbacks.
7. Treating prompts as versioned behavior with evaluation cases.
8. Maintaining provider-specific facts in dated references.

## Demonstration rules

- Show one workflow deeply rather than all seven skills superficially.
- Use original or licensed inputs.
- Never promise exact model behavior, detector scores, or imitation of a real person.
- Mention the provider, model surface, region, and verification date when relevant.
- End with a specific contribution request: evaluation case, official-reference correction, translation, or reproducible failure.
