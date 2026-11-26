---
name: tldr-for-big-answers
description: Puts a short TLDR at the top of every big answer, and gives a whole-chat TLDR when a conversation gets long. Use whenever a reply runs past about 20 lines, has two or more sections, tables or code blocks, or ends a multi-step investigation; whenever a chat has many turns; and whenever the user says TLDR, summarise, recap, "where are we", or "what did we find".
---

# TLDR for big answers

## When an answer is "big"

Add a TLDR when any of these is true:

- The reply is longer than about 20 lines.
- It has two or more headings, a table, or more than one code block.
- It ends an investigation (code search, DB queries, logs, CI) with several findings.
- The user asked for a TLDR, summary, or recap.

Short, direct answers get no TLDR. Do not label a two-line answer "TLDR".

## Answer TLDR (top of every big answer)

Put it first, before any heading or detail:

```markdown
**TLDR:** <1-3 sentences, max ~60 words>
```

It must say:

1. **The outcome**: what happened, what was found, or what was done.
2. **The key fact**: the main cause, number, ID, or file, using real names.
3. **The action**: what the user needs to do next, or "nothing to do" if that is true.

Rules:

- Plain words and complete sentences. No arrow chains, no invented labels.
- Nothing in the TLDR that the body does not support.
- If something is unverified, say so in the TLDR. Do not hide it in the body.
- Do not repeat the TLDR as a "Summary" at the bottom.

## Chat TLDR (when the conversation is long)

Give a chat TLDR when the chat has about 5 or more substantial turns and the user comes back with a new question, asks "where are we", or the topic changes. Put it before the new answer:

```markdown
**Chat TLDR so far**
- **Asked:** <what the user wanted, in one line>
- **Found:** <the main findings, 1-3 bullets>
- **Changed:** <files edited, commits, PRs, or "no code changes">
- **Open:** <unresolved questions or next steps, or "nothing open">
```

Keep it to about 6 bullets. Link PRs and cite files with backticks.

## Example

User asks why `test_main.py` fails after a change to the upload endpoint. The investigation covers the endpoint, the CSV and git history.

```markdown
**TLDR:** The test fails because `statement.csv` lost its `category` column, not
because of the endpoint. The column check now returns 400 instead of 200 (`loaded == 9`
never runs). Restore the column from git, and send only the description to Claude in code.

<details follow>
```
