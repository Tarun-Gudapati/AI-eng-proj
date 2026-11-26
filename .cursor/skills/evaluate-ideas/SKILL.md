---
name: evaluate-ideas
description: >-
  Scores a proposed idea with why it is good, why it is bad, and a percentage
  chance it will work in this context. Use when the user pitches an approach,
  architecture, feature, refactor, product idea, or workaround; asks if an idea
  is good or will work; wants a score, likelihood, or verdict; or says
  "evaluate this", "is this a good idea", or "what are the chances".
---

# Evaluate Ideas

Judge the idea in **this** codebase, team, and constraints — not in the abstract.

Skip a full verdict when the user already decided and only asked you to implement. If that settled approach is weaker than a clear alternative, use the short pushback from the oppose-inefficient-ideas rule instead.

## Output (always this shape)

```markdown
## Idea verdict

**Chance this works: XX%** — <one sentence: the single strongest reason for that number>

**Why it's good**
- <concrete upside, tied to this repo / goal>

**Why it's bad**
- <concrete downside, failure mode, or cost>

**Better idea** (omit if the proposed idea is already the best)
- <simpler / safer / more maintainable path, and why it wins>
```

Then:
- If the better path **changes scope or user-visible behavior**, ask before doing it.
- Otherwise implement the better path and say why in one short line.

Keep it short: 1–3 bullets per section. No pep talk, no hedging paragraphs.

## What "works" means

**Chance this works** = likelihood the idea delivers the intended outcome **here** without creating more cost than value.

Score the real-world combo of:

| Factor | High score when | Low score when |
|---|---|---|
| Fit | Matches existing patterns, stack and the study plan | Fights the repo or the plan, adds a new stack mid-week |
| Value vs cost | Small change, clear payoff | Extra moving parts for little gain |
| Risk | Reversible, localized, proven | Fragile, dual paths, production-only failures, hard to undo |
| Unknowns | Assumptions checked in code/data | Relies on guesses, "should work", or one happy-path run |
| Ownership | User is clearly maintaining this surface | Unauthorized access, exploit, or out-of-scope system |

## Scoring (5-point steps only)

Never use fake precision (`73%`). Pick one band, then a 5-point step inside it.

| % | Meaning |
|---|---|
| **85–95** | Proven here. Small surface. Clear payoff. Do it. |
| **70–80** | Workable. One or two caveats you can handle. |
| **50–65** | Mixed. A better path exists, or a key unknown remains. |
| **25–45** | Likely to fail, cost more than it saves, or fight the codebase. |
| **5–20** | Do not do this. Harm, illegality, or almost-certain waste. |

Cap the score at the **weakest** decisive factor. A clever idea that breaks in production is not 80%.

If evidence is thin, say so in the one-line reason and **knock 10–20 points** for unknowns. Do not invent confidence.

## Honesty rules

- Always fill **both** good and bad. If one side is empty, write `- None that matter.` — do not skip the heading.
- Do not inflate the % to be nice. Do not tank it to look smart.
- Separate "could work in a greenfield app" from "will work in this repo."
- Name the failure mode, not a vibe (`json.loads` on a fenced reply, dual write paths, extra service to deploy).
- If there are two ideas, score **each** with the same template.
- If the user is asking you to comply with a weak idea, do not comply first and evaluate later. Verdict first.

## Quick examples

**Weak:** "Start a phone voice agent tonight instead of the planned build."

- Chance: **20%** — a new stack (audio, phone line, turn timing) on top of an unfinished build, mid-week.
- Good: Real user and real cost saving later.
- Bad: The open build stays open; plan changes belong to Sunday.
- Better: a text agent with tool calls in the planned agent week; voice after the goal date.

**Strong:** "Fix the null check in the mapper the user owns, matching nearby code."

- Chance: **90%** — localized, same pattern already in the file.
- Good: Small, reversible, tests the actual bug.
- Bad: None that matter.
- Better: omit.

**Mixed:** "Stand up a new worker + queue for one nightly email."

- Chance: **40%** — new moving part for a job the existing worker already can run.
- Good: Isolation; easier to scale later if volume grows.
- Bad: Deploy surface, ops, and failure modes for one job.
- Better: add the job to the existing worker unless volume already requires isolation.
