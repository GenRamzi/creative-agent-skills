# Support matrix

Last project-wide review: 2026-08-04

This matrix records the documentation baseline used to write the provider adapters. It is not a promise that every model is available in every country, plan, UI, or API account.

| Domain | Provider surface | Documented target | Coverage in this project | Official source |
| --- | --- | --- | --- | --- |
| Agent Skills | Claude Code | Agent Skills standard and plugin skills | Skill layout, discovery descriptions, supporting references | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Distribution | Claude Code | GitHub marketplace and plugin manifest | Root marketplace with one installable plugin | [Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) |
| Text prompts | Anthropic | Current Claude model families | Clear instructions, context, examples, structured sections, tool direction | [Claude prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| Text prompts | OpenAI | Current GPT and reasoning model surfaces | Instruction hierarchy, examples, context, snapshots, eval discipline | [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) |
| Text prompts | Google | Gemini | Clear constraints, examples, long-context layout, multimodal references | [Gemini prompting](https://ai.google.dev/gemini-api/docs/prompting-strategies) |
| Images | OpenAI | GPT Image 2 | Generation, editing, compositing, text, preservation rules | [GPT Image prompting](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide) |
| Images | Google | Nano Banana family | Generation, editing, multi-turn and multi-reference briefs | [Nano Banana](https://ai.google.dev/gemini-api/docs/image-generation) |
| Video | Google | Gemini Omni Flash preview | Generation, conversational edits, single-scene and audio direction | [Gemini Omni Flash](https://ai.google.dev/gemini-api/docs/omni) |
| Video | Google | Veo 3.1 | Text/image video, audio prompts, frames, extension, references | [Veo 3.1](https://ai.google.dev/gemini-api/docs/veo) |
| Video | ByteDance / BytePlus | Seedance 2.0 series | ModelArk-aligned creative brief and reference mapping | [Seedance 2.0 prompt guide](https://docs.byteplus.com/en/docs/ModelArk/2222480) |
| Video | ByteDance | Seedance 2.5 | Timed multi-shot, multimodal references, extension and editing concepts | [Seedance 2.5 launch](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) |
| Video | Kling AI | Kling Video 2.x/3.x surfaces | Core scene formula plus model-verification step | [Kling prompt guide](https://kling.ai/quickstart/text-to-video-prompt-guide) |
| Speech | ElevenLabs | Eleven v3 and Voice Design | Voice brief, tags, pronunciation, dialogue, testing | [TTS best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices) |
| Music | Suno | Simple and Custom modes | Style, lyrics, structure, instrumental and Exclude workflows | [Suno music help](https://help.suno.com/en/categories/550017-making-music) |

## Confidence labels

- **Documented:** a first-party source explicitly describes the behavior.
- **Portable:** a provider-neutral creative practice that does not depend on a hidden capability.
- **Verify in surface:** availability, parameter value, or model ID may vary by region, plan, UI, or preview state.
- **Experimental:** the provider describes the feature as preview, beta, or inconsistent.

Provider references in each skill use these distinctions in prose. Open a provider-drift issue when observed behavior conflicts with the linked source.
