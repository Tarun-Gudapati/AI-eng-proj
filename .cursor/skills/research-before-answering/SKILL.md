---
name: research-before-answering
description: Does the verification research itself before replying instead of handing the user a list of "check X" items. Use whenever the user asks what needs to change, whether something is safe or will work, how to upgrade or migrate (models, SDKs, packages, APIs, frameworks), or asks about external facts (limits, IDs, pricing, deprecations), and whenever the agent is about to write "verify", "confirm", or "check that" in an answer.
---

# Research before answering

The user wants findings, not homework. Any fact the agent can check with its own tools (code search, file reads, web search/fetch, shell) must be checked before replying.

## Rules

1. **No unverified "go check" items.** Before sending, scan the draft for "verify", "confirm", "make sure", "check that", "I'm assuming". For each one, either do the check now, or say exactly why it can't be done from here (needs prod access, a paid API call, a secret, or a human decision).
2. **External facts come from primary sources fetched this session.** Model IDs, limits, pricing, deprecation dates, breaking changes: fetch the vendor's docs (overview, migration guide, deprecations, pricing). Training memory is not a source. Cite the page.
3. **Trace the change through the code, not just the config.** For every value being changed, find every consumer. Pay most attention to:
   - shared settings that also apply to *other* consumers (e.g. one `MaxTokens` used by two different models)
   - request fields the code sends, checked against the new version's rules
   - response parsing (new block or event types, new stop reasons)
   - timeouts and watchdogs that assume old timing behaviour
   - prompts and templates whose wording the new version treats differently
4. **Re-check your own earlier claims** against what you just fetched. If one was wrong (e.g. a date that isn't actually a deadline), correct it in one line.
5. **Don't spend money or touch prod without asking.** Live API calls that bill, deploys, and data writes need the user's OK. Offer them as a next step instead.

## Answer shape

- First line: the verdict (e.g. "Config alone is not enough: two code changes are needed").
- Then **Must change**: concrete breakage risks, each with its cause in the code (file + line) and its source in the docs.
- Then **Should change**: cost, quality, or robustness items.
- Then **Verified, no change needed**: short, so the user knows it was checked.
- Last: anything that really needs the user, and why.

## Domain checklists

- LLM model upgrades (Anthropic/OpenAI etc.): see [model-upgrade-checklist.md](model-upgrade-checklist.md)
