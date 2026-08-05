# Creative Agent Skills project brief

## One sentence

Creative Agent Skills is an open-source Claude Code plugin that turns creative briefs into structured, provider-aware prompt packages for writing, images, video, voice, music, and prompt evaluation.

## The problem

Creative AI workflows often fail for repeatable reasons: the brief is underspecified, model settings are mixed into prose prompts, preservation rules are missing, provider capabilities drift, and outputs are judged without explicit acceptance criteria.

Prompt collections alone do not solve this. Teams need reusable workflows that separate stable creative reasoning from changing provider controls and that make important outputs testable.

## The product

The repository packages seven focused Agent Skills:

- video prompt engineering;
- image prompt engineering;
- natural-writing revision;
- LLM prompt engineering;
- voice prompt engineering;
- music prompt engineering;
- rubric-based prompt evaluation.

Each creative skill returns a common package: interpretation and assumptions, a final copy-paste prompt, separate platform settings, variables or reference mappings, hard constraints, and a validation checklist.

## Who it is for

- creators building repeatable AI production workflows;
- agencies and studios standardizing prompt quality;
- teams using Claude Code as a creative-production interface;
- model and platform providers seeking tested usage patterns;
- educators and researchers evaluating Agent Skill behavior.

## Differentiation

- **Workflow over prompt dumps:** skills define a repeatable production process and output contract.
- **Provider-aware, not provider-locked:** stable methods are separated from dated provider references.
- **Preservation first:** editing tasks explicitly state what must remain unchanged.
- **Evaluation included:** important workflows include observable assertions and regression cases.
- **Bilingual onboarding:** English and Arabic documentation are maintained together.
- **Responsible positioning:** the project does not promise AI-detector evasion, fabricated capabilities, or authorship misrepresentation.

## Public proof points

- Installable Claude Code marketplace and plugin manifests
- Versioned GitHub releases: [Releases](https://github.com/GenRamzi/creative-agent-skills/releases)
- Passing validation and unit-test workflow: [Actions](https://github.com/GenRamzi/creative-agent-skills/actions)
- Complete, reviewable output examples: [Examples](../examples/README.md)
- Dated provider support matrix: [Support matrix](SUPPORT_MATRIX.md)
- Agent Skill conformance and security review in CI using [SkillConform](https://github.com/GenRamzi/skillconform)

## Near-term milestones

The next stage should focus on reproducible adoption evidence:

1. Confirm installation on Windows, macOS, and Linux with exact Claude Code versions.
2. Publish the first with-skill versus clean-baseline evaluation for `natural-writing`.
3. Add sanitized community examples from at least five independent users or teams.
4. Establish a repeatable provider-drift update cadence backed by first-party sources.
5. Earn the first external contributors for evaluation cases, references, or translations.

## Partnership opportunities

- **Creators and studios:** pilot one skill on a real, sanitized workflow and report usability gaps.
- **Model providers:** review provider adapters and supply authoritative documentation corrections.
- **Evaluation teams:** help design reproducible baselines and assertion-level grading.
- **Marketplaces and directories:** list the plugin and link to the installation commands.
- **Sponsors and investors:** support evaluation runs, provider verification, documentation, and broader ecosystem integrations.

For a public pilot, listing, research collaboration, or sponsorship discussion, open a GitHub issue with non-confidential context and a contact path.

## Due-diligence links

- [Architecture](ARCHITECTURE.md)
- [Roadmap](../ROADMAP.md)
- [Governance](../GOVERNANCE.md)
- [Security policy](../SECURITY.md)
- [Contribution guide](../CONTRIBUTING.md)
- [License](../LICENSE)
- [Changelog](../CHANGELOG.md)

## Important limitation

Provider names, capabilities, interfaces, and limits change. The repository records verification dates and should not be treated as a substitute for current first-party product documentation.
