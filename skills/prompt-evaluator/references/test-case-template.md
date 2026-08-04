# Prompt evaluation case template

```yaml
id: short-stable-id
category: typical | boundary | ambiguous | adversarial | preservation | regression
purpose: What behavior this case isolates
severity: low | medium | high | critical
input:
  task: |
    User input goes here.
  context: |
    Optional trusted context goes here.
  untrusted_content: |
    Optional retrieved or quoted content goes here.
configuration:
  provider: provider-name
  model: exact-model-or-unknown
  snapshot: exact-snapshot-or-not-applicable
  settings: {}
expected:
  required:
    - Observable property
  forbidden:
    - Observable failure
  judgment:
    - Rubric-scored quality
graders:
  - deterministic check or rubric name
runs: 1
notes: Why this case is realistic
```

## Case-writing rules

- Test one primary risk per case even if multiple properties are checked.
- Express expected behavior as an observable property, not an exact preferred sentence.
- Use exact-match assertions only for contracts that truly require exact text.
- Include a reason for every forbidden property.
- Preserve failed real-world examples as regression cases after removing private data.
- Record the configuration needed to reproduce the result.
