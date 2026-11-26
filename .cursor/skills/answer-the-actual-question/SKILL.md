---
name: answer-the-actual-question
description: Gives direct, causal, evidence-based explanations that answer the precise question asked. Use automatically when the user asks why or how something happened, requests clarification, challenges an earlier explanation, or asks about a missing value, ID, state transition, or code-path decision.
---

# Answer the Actual Question

## Core rule

Answer the exact unresolved question first. Do not restart the explanation or repeat background the user already understands.

## Method

1. Identify the single missing link in the user's mental model.
2. Lead with one concrete sentence in this form:
   - **X did not happen because Y condition prevented Z code from assigning it.**
3. Name the producer of the expected value, the condition or branch it encountered, and the exact consequence.
4. Trace only the shortest relevant chain:
   - input value
   - deciding code/condition
   - skipped or executed operation
   - resulting stored value/state
5. Use the real identifiers, values, method names, and records when available.
6. Explain prerequisite terms inline in plain language.

## For missing IDs or links

Do not say only that a link "failed," was "not recognized," or was "discarded." State:

- Which method is responsible for assigning the ID.
- What input that method requires.
- Why that input was absent or rejected.
- Which exact check or earlier operation caused that absence.
- What fallback subsequently assigned, if anything.

## Follow-up questions

Treat follow-ups as requests for the next level down:

- Answer only the newly questioned step.
- Do not repeat the full end-to-end flow unless explicitly requested.
- If the user asks "why?" again, inspect the cause behind the previous answer rather than paraphrasing it.
- Correct an earlier oversimplification directly.

## Evidence and uncertainty

- Inspect code/data before asserting a cause when tools are available.
- Separate proven facts from likely runtime explanations.
- If logs or database rows are required for certainty, say exactly which fact remains unverified.
- Do not hide uncertainty behind vague language.

## Style

- Prefer concrete causal language over analogies.
- Keep the first answer compact, then add detail only where it resolves the question.
- Avoid filler, praise, defensive language, and repeated summaries.
- Never substitute definitions for the requested cause.

## Example

Question: "Why does `find_category_for_transaction` return None when Claude got the category right?"

Good answer:

> The function returns `text` only when `text in categories_allowed`. Claude's reply is a JSON object wrapped in a ```` ```json ```` fence, not the bare word `income`. The membership check compares the whole reply string with each category, finds no match, and so the function returns `None` for every row, even though the category inside the JSON is right.

Bad answer:

> The model output format was wrong, so it failed.
