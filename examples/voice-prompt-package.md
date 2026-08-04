# Voice direction package

## Brief interpretation

Design a trustworthy American-English narrator for a short technology documentary. The delivery should feel attentive and grounded, not like a trailer, commercial, or synthetic announcer. Assumption: the selected voice interface supports natural-language voice design and line-level delivery direction.

## Voice design prompt

```text
An adult American-English documentary narrator with a clear, grounded mid-range voice. Calm confidence, natural conversational rhythm, precise consonants without sounding overly polished, and a slight warmth that suggests curiosity rather than salesmanship. The voice should remain close and human at low intensity, with restrained emphasis on important facts. Avoid a booming trailer tone, radio-announcer brightness, exaggerated breathiness, vocal fry, theatrical suspense, and artificial cheerfulness.
```

## Delivery direction

```text
Speak as though explaining an important discovery to one attentive listener. Begin quietly and directly. Use short pauses at thought boundaries, not after every phrase. Emphasize the contrast in “faster, but not necessarily better” without increasing volume dramatically. Keep the final sentence reflective and complete; do not trail off.
```

## Sample script

```text
The system finished the task in seconds.

That looked like progress.

But speed only mattered if the answer could survive a second look.
```

## Pronunciation notes

| Term | Direction |
| --- | --- |
| API | Say each letter: A-P-I |
| SQL | Use the project's chosen pronunciation consistently; ask when unspecified |
| GenAI | Prefer “gen A-I” unless the audience uses another established form |

## Exclusions

- No imitation of a real person's voice.
- No trailer voice, shouting, whispering, singing, or excessive dramatic pauses.
- No invented accent details beyond the brief.
- No promise of exact duration, identity, or emotional performance across every generation.

## Validation checklist

- [ ] The speaker remains intelligible at normal playback speed.
- [ ] Pauses follow meaning rather than punctuation mechanically.
- [ ] Emphasis is restrained and consistent with documentary narration.
- [ ] Acronyms and technical terms are pronounced consistently.
- [ ] The result does not resemble a named real person.

## Controlled fallback

If the result sounds promotional, remove all emotion adjectives except `calm`, lower the requested intensity, and add: `Treat every sentence as information, not a slogan.`
