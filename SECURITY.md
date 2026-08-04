# Security Policy

## Supported versions

Security fixes are applied to the latest release. Provider documentation drift and ordinary prompt-quality problems are not security vulnerabilities and should use a public issue.

## Reporting a vulnerability

Do not open a public issue for a vulnerability that could expose secrets, execute unintended commands, load untrusted content, or create a supply-chain risk. Use GitHub's private vulnerability reporting feature for this repository. Include:

- Affected version and file.
- Reproduction steps and realistic impact.
- A minimal proof of concept, without live credentials or personal data.
- A suggested mitigation, if known.

Maintainers will acknowledge a valid report, investigate it, and coordinate a fix before public disclosure. Never include API keys, authentication tokens, private prompts, or personal data in issues or test fixtures.
