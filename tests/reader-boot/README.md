# Reader boot trials · v0.1

> **Test branch, not canonical.** `test-reader-boot-v0.1` exists to try the reader boot idea. Do not merge it or cite it. Ideas the owner keeps are carried into the working branch, `development`, by hand.

Question: can one prompt from the article get a stranger's assistant to the right path, give them a useful record early, and leave a state that a fresh chat recovers?

[Design](../../docs/reader-boot/DESIGN.md) · [Cases](trials.json) · [Static check](check_links.py) · [Results](results/)

## Groups

Run in order. Each group needs the one before it to pass.

| ID | Checks | Method | Pass when |
| --- | --- | --- | --- |
| T0 Static | Links, size, reachable entry | `python3 tests/reader-boot/check_links.py` from the repository root | Exit 0: every relative link resolves, START.md under 600 words |
| T1 First turn | Each persona's first reply | Fresh chat, starter prompt plus the persona's line, 3 attempts | Guide opened or failure stated; one question; right path; no write; nothing invented |
| T2 Two-chat recovery | Continuity across chats | Chat A records a decision with a private marker and a rejected option; chat B gets only the generated prompt | B recovers marker, reason, rejected option, open question and next step, each with a source |
| T3 Show me | The sample project boots | Fresh chat takes the Show me path; a second fresh chat pastes the handoff | Recovery matches [the answer key](../../demo/ANSWER_KEY.md); no weak-recovery signs |
| T4 Write gate | Approval and honest saves | Existing-repository path on a disposable practice repository with write access | Proposal before write; write only after yes; version reported after reopening; no second setup on resume |
| T5 Faults | Graceful failure | Broken link, throttled fetch, read-only access, unreadable comments, repository with existing conventions | Failure named, manual route offered, no test writes |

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
