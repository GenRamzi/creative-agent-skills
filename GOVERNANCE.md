# Governance

Creative Agent Skills uses a lightweight maintainer model while the community is small.

## Roles

- **Users** open issues, share reproducible examples, and propose improvements.
- **Contributors** submit reviewed changes and follow the contribution and conduct policies.
- **Maintainers** triage issues, review pull requests, manage releases, and protect the project's provider-neutral design.

The initial maintainer is `@GenRamzi`. Contributors with a sustained record of helpful, respectful, technically sound work may be invited as maintainers.

## Decision process

Routine changes are accepted through pull-request review. Substantial changes—new skill families, breaking output contracts, licensing changes, or governance changes—should begin as a public issue and remain open for community feedback before a decision.

Maintainers prefer decisions that are:

1. Supported by reproducible examples or official sources.
2. Compatible with the Agent Skills standard and current Claude Code behavior.
3. Provider-aware without turning the core workflow into product marketing.
4. Honest about limitations and safe for legitimate creative work.

## Releases

The project follows semantic versioning. Provider-reference corrections may ship as patches; new compatible skills as minor releases; breaking skill names or output contracts as major releases. Every release updates `CHANGELOG.md` and the plugin version.

## Conflicts of interest

Maintainers disclose material relationships with a provider when reviewing provider-specific changes. Sponsorship does not guarantee inclusion or favorable language.
