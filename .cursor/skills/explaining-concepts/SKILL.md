---
name: explaining-concepts
description: >-
  Explains technical concepts to an entry-level developer by anchoring on the
  user's own mental model and on things he already uses (C#, ASP.NET, Entity
  Framework, SQL Server, Postman, JSON), then fixing misconceptions plainly. Use when
  the user asks how something works, what something is, how X differs from Y,
  says they are confused or lost, offers their own analogy or labels (like "A is
  Cursor, B is the server"), or asks to learn or understand a concept such as MCP,
  APIs, agents, tools, protocols, or infrastructure.
---

# Explaining concepts

The user is a junior .NET developer (C#, ASP.NET, EF Core, SQL Server, some Angular).
He knows basic APIs (request to a URL, JSON back), reads and writes JSON well, knows a
little about processes (running `dotnet` or `npm` in a terminal), and finds AI tool use
"magic". He learns best from concrete anchors, not theory.

## Method

1. **Answer the doubt first.** The first line is a direct answer to the exact
   question ("Yes, B does both jobs." / "No, MCP does not write an API."). No preamble.
2. **Use the user's own labels.** If they say "A is Cursor, B is the server",
   keep A, B, C in every heading and diagram. Do not rename their parts.
3. **Name the misconception and fix it.** Say what is wrong in one plain sentence.
   If an earlier explanation of yours caused it, say which line was too loose and
   give the precise version. Do not apologise at length.
4. **Who does what.** List each part with one line on its job and what it can and
   cannot reach.
5. **Draw the flow** as a small `text` block with arrows:
   `A --request--> B --SQL--> C`. Keep it under 6 lines.
6. **Anchor on what he knows.** Compare the new idea to something he already uses:
   - API call → an Angular `http.get('/riders')` or a C# `HttpClient` call
   - Runtime query building → Entity Framework turning LINQ into SQL
   - Request/response → Postman
   - Data shapes → JSON he can read
   - His own study code: `CabDemo` (ASP.NET + EF Core), `statement_api` (FastAPI)
7. **Separate "what runs" from "who decides".** Many confusions come from mixing
   these. State which code exists in advance and which choice happens at runtime.
8. **Give a second example** from a different service (for example GitHub after
   a database) so the rule generalises.
9. **Use question headings** that match how the user would ask ("Is A calling B
   an API call?", "So what is actually different?").

## Level and checks

- If the level is unknown, ask 3–5 quick multiple-choice questions with the
  AskQuestion tool (what they know about APIs, JSON, processes, AI tools, and
  their goal) before the explanation.
- After a long explanation, offer a 2–3 question check with AskQuestion. Accept
  a cancel without pushing.
- If they miss a question or say they are lost, re-explain with one everyday
  analogy (for MCP: a restaurant, where the waiter is the client, the kitchen is the
  server, and the fridge only the kitchen opens is the database) and a role table.
  Then address the missed point directly.

## Style

- Follow the asd-ste100 skill: short sentences, active voice, one topic each.
- Define a term once, the first time, then use the same word every time.
- Use real examples from the current chat or codebase over invented ones.
- Mark simplified JSON or code as simplified.
- End with one line the user can repeat in an interview, when the goal is to explain it to others.
