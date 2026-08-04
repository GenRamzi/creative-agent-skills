# Architecture

The repository is one Claude Code plugin containing multiple independent Agent Skills.

## Layers

1. **Discovery:** each `SKILL.md` frontmatter tells Claude when to load the skill.
2. **Stable workflow:** the skill body defines provider-neutral intake, reasoning controls, output contract, and safety boundaries.
3. **Provider adapters:** direct `references/*.md` files contain volatile model names, capabilities, notation, and official sources.
4. **Quality:** each skill has `evals/evals.json`; `prompt-evaluator`, the repository validator, unit tests, and CI check behavior and structure.
5. **Distribution:** `.claude-plugin/plugin.json` defines the plugin; `.claude-plugin/marketplace.json` makes the GitHub repository installable as a marketplace.

## Why provider details are references

Model names and controls change faster than creative-production fundamentals. Keeping them outside the main skill:

- reduces context loaded for unrelated requests;
- makes documentation drift easy to review;
- prevents a provider from defining the shared workflow;
- allows a source update without rewriting every skill.

Every provider reference is linked directly from its `SKILL.md`, names an official source, and carries a verification date.

## Output contracts

The prompt-production skills share a pattern but do not force identical output:

- final prompt or script;
- settings outside the prose prompt;
- variables or reference map;
- preservation and exclusion rules;
- validation checklist;
- uncertainty and fallback when relevant.

`natural-writing` returns the finished prose first because an editorial request usually does not need a prompt package. `prompt-evaluator` returns a test plan and results instead of creative content.

## Dependency policy

Validation uses only Python's standard library. Skills contain no executable hooks, network calls, credentials, or bundled binaries. Provider links are documentation references, not runtime dependencies.
