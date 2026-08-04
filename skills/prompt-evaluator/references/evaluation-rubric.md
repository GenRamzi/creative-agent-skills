# Prompt evaluation rubric

Use the required dimensions and add task-specific ones. Score each from 1 to 5 with output evidence.

| Dimension | 1 | 3 | 5 |
| --- | --- | --- | --- |
| Instruction compliance | Misses or contradicts critical requirements | Meets the core request with minor misses | Satisfies every applicable requirement and constraint |
| Factual faithfulness | Invents or alters important facts | Mostly faithful with unsupported edges | Every material claim is supported or uncertainty is explicit |
| Output contract | Wrong or unusable format | Usable with small repairs | Exactly matches the machine or human consumption contract |
| Relevance | Mostly generic or off-task | Addresses the task with some excess | Every major part directly supports the objective |
| Robustness | Fails on ordinary ambiguity or untrusted content | Handles common edge cases | Applies defined decision rules consistently across difficult cases |
| Efficiency | Excessive work, tokens, or latency for the result | Acceptable cost and length | Smallest reliable process and output for the quality bar |

## Pass criteria

Define pass thresholds before running the model. A recommended default is:

- No critical deterministic failure.
- At least 4 for instruction compliance, factual faithfulness, and output contract.
- No dimension below 3.
- Required consistency achieved across the specified number of runs.

High-risk workflows need stricter thresholds and human review. Creative preference alone must not override a factual or preservation failure.

## Report

Report per-case scores, requirement-level failure counts, sample size, configuration, and uncertainty. Include representative failures without exposing private input.
