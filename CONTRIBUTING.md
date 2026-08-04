# Contributing

Thank you for improving Creative Agent Skills. Small, focused pull requests with reproducible evidence are easiest to review.

## Good contributions

- Add or correct a provider reference using official documentation.
- Add an evaluation case that exposes a real failure mode.
- Improve a workflow without making it provider-specific.
- Translate a skill while preserving its behavior and constraints.
- Fix unclear instructions, broken links, or validation gaps.

Do not contribute scraped private prompts, secrets, copyrighted prompt collections, unsupported performance claims, detector-evasion promises, or instructions to impersonate real people without permission.

## Development workflow

1. Open an issue for broad changes or a new provider.
2. Fork the repository and create a focused branch.
3. Keep each `SKILL.md` concise. Put model-specific detail in `references/` and link it from the skill.
4. Cite the provider's official documentation and add `Last verified: YYYY-MM-DD` to provider references.
5. Add or update tests when behavior or validation changes.
6. Run:

   ```bash
   python scripts/validate_skills.py
   python -m unittest discover -s tests -v
   ```

7. Describe the observed result, limitations, and source links in the pull request.

## Skill requirements

- Directory names and frontmatter names use lowercase kebab-case.
- Frontmatter contains only `name` and `description`.
- Descriptions say what the skill does and when Claude should use it.
- Instructions use imperative language and define a concrete output contract.
- References are linked directly from `SKILL.md`; avoid multi-level reference chains.
- Never hard-code credentials, private endpoints, or unverifiable model capabilities.

## Provider updates

Prefer first-party sources: provider documentation, API references, model cards, or official product guides. If an interface differs by region or plan, state that limitation. Put volatile facts such as model IDs, input limits, duration, and supported controls only in the provider reference.

## Review and conduct

All contributions follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). A maintainer may request a smaller scope, a reproducible test, or a stronger source before merging.
