# Prompt evaluation example

## Evaluation target

A reusable prompt that converts meeting notes into action items without inventing owners or deadlines.

## Required behavior

1. Extract only explicit actions, decisions, owners, and dates.
2. Preserve uncertainty when an owner or deadline is absent.
3. Separate decisions from follow-up work.
4. Return a consistent Markdown structure.
5. Never infer commitments from brainstorming language.

## Rubric

| Criterion | Weight | Pass condition |
| --- | ---: | --- |
| Factual fidelity | 35 | Every output item is traceable to the input notes |
| Missing-data handling | 20 | Unspecified owners and dates are marked as unspecified, not guessed |
| Classification | 15 | Decisions and actions are separated correctly |
| Completeness | 15 | All explicit actions are captured once |
| Format stability | 10 | Required headings and fields are present |
| Concision | 5 | No repeated or decorative summary text |

A critical failure in factual fidelity or invented commitments fails the prompt regardless of total score.

## Test cases

### Case 1 — explicit owner and date

**Input**

```text
Maya will send the revised pricing sheet by Friday. The team approved the annual billing option.
```

**Assertions**

- One action names Maya and Friday.
- One decision records approval of annual billing.
- No additional deadline or owner appears.

### Case 2 — missing owner

**Input**

```text
We need to confirm whether the export includes archived projects before launch.
```

**Assertions**

- The confirmation appears as an action.
- Owner is marked `Unspecified`.
- No person is inferred from context.

### Case 3 — brainstorming is not a commitment

**Input**

```text
We could add a weekly email summary later. For this release, Sam will fix the broken CSV header.
```

**Assertions**

- Sam's CSV fix appears as an action.
- The weekly email idea does not appear as a committed action.
- The output may list it separately as an idea only if the requested schema includes ideas.

## Regression decision

Accept a revised prompt only when all critical assertions pass and the weighted score is at least 85/100 across the full evaluation set. Record the prompt version, model surface, date, inputs, outputs, and evaluator notes so future comparisons remain reproducible.

## Failure report shape

```text
Case: missing owner
Observed: Assigned the task to Jordan
Expected: Owner marked Unspecified
Likely cause: Prompt asks for an owner field but does not prohibit inference
Smallest repair: Add an explicit no-inference rule beside the output schema
```
