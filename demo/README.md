# Show me: a ready-made project to resume

> **Test branch, not canonical.** `test-reader-boot-v0.1` exists to try the reader boot idea. Do not merge it or cite it. Ideas the owner keeps are carried into the working branch, `development`, by hand.

For readers who want to see continuity work before using their own project. Nothing is saved anywhere. The sample is fictional.

## For the assistant

Run this when the reader wants to see how it works and has no project yet.

1. Say in two sentences what will happen: a small saved project lives in this repository, and a brand-new chat will pick it up from those files alone.
2. Don't summarize the sample's decisions here. The point is that the next chat recovers them from the files.
3. Give the reader the resume prompt from [sample-project/HANDOFF.md](sample-project/HANDOFF.md) exactly, in one copyable block.
4. Ask them to open a new chat, paste it, then compare the answer with the answer key: https://github.com/amulbham/git-project-memory/blob/test-reader-boot-v0.1/demo/ANSWER_KEY.md
5. If they come back, ask what matched and what didn't. Then offer to set up their own project through [START.md](../START.md).

## What the sample contains

| File | Holds |
| --- | --- |
| [STATE.md](sample-project/STATE.md) | Where the work stands and the next permitted step |
| [IWL.md](sample-project/IWL.md) | Decisions with reasons, including one replaced decision |
| [draft.md](sample-project/draft.md) | The guide itself, partly written |
| [HANDOFF.md](sample-project/HANDOFF.md) | The prompt for the next chat |

The answer key is kept outside the sample folder, so a recovering chat that follows the handoff has no reason to read it.
