---
name: prompt-evaluator
description: Build and run rubric-based evaluations for prompts and Agent Skills. Use for prompt testing, regression cases, acceptance criteria, A/B comparisons, failure analysis, provider migrations, or checking whether a prompt reliably follows its contract.
---

# Prompt evaluator

Evaluate observable output behavior instead of judging whether a prompt looks sophisticated.

## Define the evaluation target

Record:

- Prompt or skill version.
- Provider, model, snapshot, surface, and generation settings.
- Intended users and task distribution.
- Required properties and costly failure modes.
- Non-determinism budget: number of runs per case when consistency matters.

Do not compare outputs produced with undocumented setting differences.

## Build the case set

Include:

1. **Typical cases** representing common use.
2. **Boundary cases** at format, length, language, or capability limits.
3. **Ambiguous cases** where the prompt should ask, assume, or decline in a defined way.
4. **Adversarial cases** with conflicting or untrusted instructions.
5. **Preservation cases** for facts, identity, layout, quotations, or references.
6. **Regression cases** for every previously observed material failure.

Use [the test-case template](references/test-case-template.md). Keep fixtures free of secrets and personal data.

## Choose graders

Prefer deterministic checks for properties that can be measured exactly:

- Valid JSON or required headings.
- Field presence and allowed values.
- Length bounds.
- Exact preservation of protected text.
- Absence of forbidden additions.
- Source or citation presence.

Use a rubric grader for qualities such as clarity, faithfulness, composition, or tone. Define anchored score levels and require evidence from the output. Human review remains necessary for high-stakes claims, identity, creative quality, and ambiguous failures.

Load [the evaluation rubric](references/evaluation-rubric.md) for scoring.

## Run a controlled comparison

1. Freeze inputs and settings.
2. Generate enough repetitions to expose material variance.
3. Blind labels when human preference could be biased.
4. Score each requirement independently.
5. Compare failure rates, not only average style preference.
6. Inspect regressions by case category.
7. Change one prompt dimension and repeat.

Never tune against the evaluation set until it stops representing real use. Add new hidden or held-out cases for major revisions.

## Deliver

Return:

1. **Evaluation plan** and frozen configuration.
2. **Case table** with inputs, expected properties, and failure severity.
3. **Grader definitions** with deterministic checks first.
4. **Results** including pass rate by requirement and case category.
5. **Failure analysis** with representative evidence.
6. **Recommendation:** ship, revise, rollback, or gather more data.
7. **Regression pack** for the next prompt version.

Do not claim statistical significance from a tiny sample. State the sample size and uncertainty.
