# Your first GitHub project

[Start with one prompt](README.md#try-it) if you’d like the assistant to guide you.

You can do this in a browser. Start with one non-sensitive outline, a GitHub account and an assistant you’re allowed to use for this work. Prefer to try the idea first? [Use a document or an Asana task](WITHOUT_GIT.md).

## 1. Choose a home for the work

**Git** keeps versions of files. **GitHub** hosts Git projects and lets you inspect and edit them in a browser.

| Term | What to look for |
|---|---|
| Repository | The project’s files and history. Copy the owner and repository name from the URL. |
| Branch | A line of development. Copy the branch name shown above the files. |
| Commit | A saved revision with an identifier. Its link lets you inspect the exact version later. |

Already have a project? Use its existing repository, branch and folder with permission. Check that you have the right draft. Skip creation.

1. Sign in to GitHub and choose **New repository**. Give it a name such as `writing-practice`, choose **Private**, turn on **Add README** and select **Create repository**.
2. Open `README.md`, choose the pencil icon and write your objective and an important constraint. For example, “Draft a one-page welcome guide for garden volunteers. Use only confirmed opening hours.”
3. Choose **Commit changes**, describe what you saved and confirm on the default branch of this practice repository. Reopen the file and check the text. Open the latest commit and copy its URL.

See [GitHub’s illustrated quickstart](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories). For shared projects follow the project’s branch and review conventions.

## 2. Connect and test access

Look for GitHub in your assistant’s app or integration settings. If available, connect the intended account and authorize only the repositories you need. Organizations may require approval. See [Connecting GitHub to ChatGPT](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) for one example. Never paste passwords or access tokens into a prompt.

Replace the brackets and try this before asking for edits.

```text
Inspect [owner/repository], branch [branch], file [path].
Report the branch revision if available, summarize the file and
cite the source. Can you inspect this file’s history?
Describe any available editing and commit tools separately.
Flag anything you cannot confirm. Do not test writes or change files.
```

Compare the answer with GitHub. A correct summary alone cannot prove access to the latest version or permission to save.

- **Can read and has writing tools** — [Request a setup proposal](GETTING_STARTED.md). Confirm actual write access by reviewing the first authorized commit in GitHub.
- **Can only read** — ask for proposed edits. Review and save them yourself using step 1. Supply the resulting commit link for the handoff.
- **Cannot read the file** — check the account, repository selection, branch and path. If access is unavailable, [transfer a permitted copy](WITHOUT_GIT.md).

## 3. Choose how much structure you need

For a first project, one file and one branch can hold a draft, a short decision log and an open question. Try the [two-conversation exercise](FIRST_HANDOFF.md) before adding more files.

In my research repository I give papers and ongoing threads their own folders. I also use separate working branches, including one for the website in that same repository. A folder locates files within a revision. A branch selects a line of development across the repository. Include both in the handoff. Separate repositories can help when different groups need different access.
