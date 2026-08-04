# Maintainer guide

## Triage

Label reports by skill, provider, and type: bug, documentation drift, evaluation, translation, or feature. Ask for the exact model, surface, region, settings, input, and sanitized output when behavior cannot be reproduced.

Close requests that rely on private prompt leaks, detector-evasion promises, non-consensual identity use, or unverifiable claims. Explain the acceptable provider-neutral alternative when possible.

## Review provider changes

1. Open the first-party source and confirm its current date or model identifier.
2. Separate documented facts from contributor observations.
3. Keep volatile details in the provider reference.
4. Add a limitation when a feature is preview-only, region-limited, plan-limited, or inconsistent.
5. Update `docs/SUPPORT_MATRIX.md` if coverage materially changes.
6. Add a regression case when the change fixes observed behavior.

## Release checklist

1. Run the local validator and tests.
2. Run `claude plugin validate .` when Claude Code is available.
3. Confirm every official provider link still resolves.
4. Review the diff for credentials, private fixtures, copied proprietary prompts, and unsupported claims.
5. Update the version in `.claude-plugin/plugin.json`, `CITATION.cff`, and `CHANGELOG.md`.
6. Tag the commit as `vMAJOR.MINOR.PATCH` and publish release notes with migrations and known limitations.

The marketplace intentionally reads the version from `plugin.json`; pushing changes without a version bump does not update an installed version.
