# LLM model upgrade checklist

Fetch these first (Anthropic URLs shown; use the vendor's equivalents for other vendors):

- Models overview: `https://platform.claude.com/docs/en/models/overview` (ID, max output, context, thinking default)
- Migration guide for the target: `https://platform.claude.com/docs/en/models/<model>/migration-guide`
- Prompting guide for the target: `https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-<model>`
- Deprecations: `https://platform.claude.com/docs/en/about-claude/model-deprecations` (look at status, not just "not sooner than" dates)
- Pricing: `https://platform.claude.com/docs/en/about-claude/pricing` (base, cache writes and hits, tokenizer notes)
- Streaming: `https://platform.claude.com/docs/en/build-with-claude/streaming` (if the client streams)

Then check each item against the actual request and parsing code:

| Area | What to check |
|---|---|
| Model ID | Exact string from the docs. A wrong ID is a 4xx, usually not retried. |
| Request fields | Fields that now return 400: `temperature`/`top_p`/`top_k`, `thinking.type: enabled/disabled`, budget tokens, assistant prefill, forced `tool_choice`, removed beta headers. |
| Thinking default | Does the new model think when the request has no `thinking` field? Thinking counts toward `max_tokens` and is billed as output. |
| Per-model fields | Never add a field globally if another configured model (e.g. a cheaper fallback) rejects it. Gate it per model. |
| `max_tokens` | Must be at or below the *smallest* max output of every model that shares the setting. |
| Stream parsing | New block types (`thinking`, `signature_delta`), only `text_delta` goes into the answer, new stop reasons (`refusal`). |
| Stall/idle guards | Hidden thinking (`display: omitted`) can leave the stream silent for a long time. Compare that with idle timeouts. |
| Prompt wording | Instructions to "show reasoning / working in the response" can cause `reasoning_extraction` refusals on newer models, and they bill reasoning twice. |
| Caching | TTL supported? Minimum cacheable size? Does changing effort invalidate the cache? |
| Tokenizer | A newer tokenizer can mean about 30% more tokens: recheck the input budget, `max_tokens`, and cost. |
| Cost | Price per token × token inflation + thinking tokens. Give a direction (cheaper or dearer), not a guess. |
| Overrides | Env-specific appsettings, App Service settings, Key Vault, CI variables that override the config. |
| Other consumers | Model name used in DB columns (length), file names, email subjects, dashboards. |
