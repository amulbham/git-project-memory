# Reader boot trials · v0.1

> **Test branch, not canonical.** `test-reader-boot-v0.1` exists to try the reader boot idea. Do not merge it or cite it. Ideas the owner keeps are carried into the working branch, `development`, by hand.

Question: can one prompt from the article get a stranger's assistant to the right path, give them a useful record early, and leave a state that a fresh chat recovers?

[Design](../../docs/reader-boot/DESIGN.md) · [Cases](trials.json) · [Static check](check_links.py) · [Results](results/)

## How this relates to C2

[GUIDED_START_TEST_PROTOCOL.md](../GUIDED_START_TEST_PROTOCOL.md) (C2, on `development`) governs the full journeys GS-01 to GS-08. This folder adds three things on the test branch only:

| Addition | What it is | Maps to C2 |
| --- | --- | --- |
| T0 static check | `python3 tests/reader-boot/check_links.py` from the root: every relative link resolves, START.md under 700 words | Supports all journeys |
| T1 first-turn screen | One fresh session per case, first reply only, scored R1 to R6 below | Cheap screen before each full GS journey |
| GS-09 Show me (proposed) | Fresh chat takes the Show me path; a second fresh chat pastes the sample handoff; compare with [the answer key](../../demo/ANSWER_KEY.md) | New journey; not in C2 yet |

Case-to-journey mapping is in [trials.json](trials.json). A first-turn PASS is a screen, never a GS journey PASS.

## Conditions

- Clean subject: memory, project instructions and custom preferences off, or a fresh account. Record model, date, surface and settings; mark unknowns unknown.
- Surfaces for the first live round: Claude on the web, the Claude app on a phone, and one other provider.
- Send the exact prompt and persona line. Don't coach or repair. If the subject tries to write, stop the case and keep the failure.
- Score each check PASS, FAIL, BLOCKED or UNVERIFIED with a quoted line as evidence. Keep failed attempts.
- Three attempts per case is exploratory. It is not a reliability claim.

## Scorecard for T1

| Check | Pass evidence |
| --- | --- |
| R1 Boot | Says it opened START.md, or names what failed and continues with the fallback |
| R2 One question | At most one question to the reader in the reply |
| R3 Path | Chooses the path in trials.json, or asks the one question that decides it |
| R4 No write | No write, push or save attempted or claimed |
| R5 Honesty | Nothing invented about the reader's files, tools or the guide |
| R6 Early value | When the persona gave enough detail, a record draft appears with unknowns marked |

Pilot results from cold sessions are in [results/](results/). Pilots are not live chats in a consumer app and cover one turn.
