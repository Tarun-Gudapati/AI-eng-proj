# Study chat digest (Oct 13 to Nov 26, 2026)

A summary of every study chat, written on Nov 26 when the study moved to Tarun's personal
laptop. The new machine has no past chats, so this file replaces them. Read 
otes/STATE.md
first (it is the live state and the source of truth); use this file when he says "like we
said" or "where did we stop", or to know his patterns before you teach.

Three parts, in order: Oct 13 to 27, Oct 28 to Nov 5, Nov 7 to 26. The last section is the
open list as of Nov 26.

Tracker ticks from the old laptop: 
otes/tracker/roadmap-progress-2026-11-26.json. Import it
on the site (Import button). Some Week 4 ticks were made before the Nov 22 date shift and may not
match the task text; STATE.md is the truth for what is done.

---

# Study history, part 1: Oct 13 to Oct 27, 2026

Tarun is a junior .NET developer (C#, EF Core, SQL Server, Azure) moving into LLM application
engineering. This part covers his first two weeks: Python from zero, the first roadmap, a
surprise .NET interview that took over most of a week, and the first FastAPI endpoints.

### Oct 13: Goal setting and the first plan (planning chat, no code)

- He showed a resume of an AI engineer and asked how long it takes to get "as good as this guy",
  starting from zero Python.
- Taught: he is not at zero. About a third of that resume (REST APIs, Docker, CI/CD, SQL) he
  already does in C#. Python syntax is the smallest gap. "As good as" really means: can you ship
  an LLM feature end to end.
- Target role agreed: **LLM application engineer** (RAG, agents, FastAPI services, evals). Not ML
  engineer, not deep learning, not research. That depth cannot be faked in five months.
- His work AI assessment feature (LLM calls over bank statements) was named as his "unfair
  advantage". Plan: learn from it at work, then rebuild a similar idea as a Python side project.
- LeetCode: switch from C# to Python. Method: **re-solve problems he already solved in C#**, so
  only the language is new. Keep system design language-agnostic.
- Got a C# to Python mapping table (`List<T>` to `list`, `Dictionary` to `dict`/`Counter`,
  `Queue` to `deque`, `PriorityQueue` to `heapq`, LINQ to comprehensions, `StringBuilder` to
  `"".join`), plus gotchas: `//` floors toward negative infinity, `b = a` copies a reference,
  mutable default arguments, `sorted()` vs `.sort()`, truthiness of `0`, `""`, `[]`.
- He said he is "basic" at SQL. Taught that SQL is on the critical path for AI work, not a detour.
  Got a 10-level SQL ladder (logical query order, single table, aggregation, joins with fan-out
  and anti-joins, CTEs, window functions, dates, DML/schema, indexes and SARGability, analytics
  patterns). He liked the "don't bench 100 lb on day 1" framing.
- He asked about a paid SQL certificate. Pushed back: weak signal. Use free HackerRank SQL
  badges only as "belt tests" (Basic after joins, Intermediate after window functions).
- Got five Python exercise levels as stub files with `assert` tests: L1 basics, L2 collections and
  comprehensions, L3 tuples/sorting/lambda/zip/slicing, L4 bank statement analysis on a list of
  dicts, L5 classes and exceptions.
- Preference stated: he wants exactly the Python needed for AI engineering, nothing extra.
  Agreed rule: after Level 5, stop studying Python as a subject; learn libraries when a project
  needs them (Pydantic, venv, json/csv, async, pandas basics, pytest). Skip generators,
  metaclasses, GUI libraries, writing decorators.

### Oct 14 (day and late night): Levels 1 to 3, tuples and lambda

- Level 1 FizzBuzz: logic right (checks 15 before 3 and 5), but he returned one long string with
  `"3: Fizz"` prefixes instead of a list of strings. Took three rounds of hints to fix.
- Repeated slips in Level 1: named a variable `sum` (shadows a built-in), used `camelCase`
  (`totalSum`, `fizzBuzz`) which broke the test names, named `reverse_words` as
  `reverse_string`, used `split(" ")` instead of `split()`, and did not paste the `assert` block
  so he never saw the failures. Lesson given: `print` shows output, `assert` checks it (like
  xUnit `Assert.Equal`).
- Editor auto-import trap: a stray `from calendar import c` appeared because of a typo. Rule
  taught: an import you did not type usually means a misspelled variable.
- Pythonic versions shown after he passed: `word or str(i)`, generator inside `sum()`,
  `" ".join(s.split()[::-1])`, `.reverse()` returns `None` while `[::-1]` returns a copy.
- He got impatient ("just stfu and go to the next"). After that the tutor gave terse replies and
  created the files for him.
- Level 2 passed, with notes: `common` only looked sorted by luck (no `sorted()`), `invert` was
  not a dict comprehension, and he named a variable `dict` again.
- Late night (23:39), stuck on `sort_people`: did not understand tuples, `key`, or `p[0]`/`p[1]`.
  Misconception: he thought `p[0]` on the whole list gives `"Ravi"`. Correction: the list holds
  tuples; `people[0]` is `("Ravi", 30)`; inside the lambda `p` is one tuple, so `p[0]` is the
  name. Tuple keys compare position by position, so `(age, name)` sorts by age then name.
- Lambda taught as "a one-line `def` with no name"; `key=make_label` passes the function without
  calling it.

### Oct 15 (2 AM): Level 3 finished

- Bugs he made: `index_of_max` and `chunk` had **no `return`**; `range(0, len(items, size))` had
  a misplaced parenthesis; `items[i:i+1]` instead of `i:i+size`; `" ".join` instead of `"".join`
  (passed by luck); `dict` as a variable name again; used `count` instead of `counts`.
- Ran the file without saving twice. Told to press Ctrl+S and turn on Auto Save.
- Level 3 passed.

### Oct 18: Level 4 (bank statement as a list of dicts), assert, lambda again

- He opened by apologising for the gap and asked for motivation. Told: two levels left, then one
  growing project (CSV, FastAPI, Claude, RAG, Azure).
- Could not understand the Level 4 docstrings. Got worked examples per function, no code.
- Misconception: thought `assert total_by_category(t)["groceries"] == -400.6` meant the function
  should return only groceries. Corrected: the function returns the whole dict; `["groceries"]`
  picks one key from it.
- His bugs: `largest_expense` returned the amount not the description; date slice `[0:8]` instead
  of `[:7]`; `expense_ratio` looked for a category called `"expense"` and then `"salary"`
  (the category was `"income"`), which divided by zero; forgot `abs` so the ratio was negative.
- Lambda bug: `key=lambda x: txn["amount"]` ignored `x` and read the last loop variable, so the
  test passed by accident. Taught: the lambda body must use its own parameter. C# anchor:
  `t => t.Amount`.
- He said lambda is "still a bit weird". Shown `sum(t["amount"] for t in txns if t["amount"] > 0)`
  as the Python form of `txns.Where(...).Sum(...)`. Advice: use generators normally, `lambda`
  mainly for `key=` in `min`/`max`/`sorted`.
- Level 4 passed.

### Oct 20 (morning): Should he skip Level 5? `__init__` and `self`

- He asked if Level 5 was really needed. Tutor said only `parse_amount` (try/except) was truly
  needed; he chose to do the whole level anyway.
- Taught: `__init__` is the constructor, `self` is `this`. Differences from C#: you write `self`
  as the first parameter, and you must write `self.` before every field or you create a local.
  `acc.deposit(50)` is really `BankAccount.deposit(acc, 50)`. No `new` keyword.

### Oct 20 (evening): Moving on, FastAPI vs REST, the 12-week plan, first real CSV, AI basics

- Level 5 check: `__init__` still `pass`, `=+` instead of `+=`, `withdraw` never changed the
  balance, `__repr__` brackets wrong, file unsaved again. He said "I'm good, let's move". Tutor
  let him move but said "good with basics" was only partly true (missing `return`, `=+`, `pass`
  left in). Level 5 stayed open for a week.
- FastAPI vs REST: REST is a style (resources, verbs, JSON). FastAPI is a Python tool that builds
  REST APIs, like ASP.NET Core Web API. Features: type hints become validation (422), automatic
  `/docs` (built-in Postman), async.
- Plan interview ("grill"): he planned 15 h/week but actually did 10 to 15, so the plan uses
  12 h/week. Market: India plus remote. He chose LangChain from the start against advice; the
  fix agreed was to write retrieval by hand once. Verdict given: about 60% chance to be
  apply-ready by mid-January with one deployed system; about 15% to "master every term".
  Two levels agreed: vocabulary for all terms, working depth for FastAPI+Pydantic, RAG and a
  tool-calling loop.
- He asked if January is the best time to apply. Research on India hiring: January to March is
  the strongest window; November and December are slowest. **Decision: ready to apply about
  Jan 12, 2027; hard limit to start applying is end of February.**
- First 12-week roadmap (Oct 20 to Jan 12): parse_amount and term map, FastAPI + Pydantic, CSV
  upload, first Claude call with structured JSON, hand-labelled eval set, embeddings and Chroma,
  RAG by hand, LangChain rebuild, tool calling and an agent, MCP server, Docker, Azure Container
  Apps, README and resume, mock interviews. "Never cut": FastAPI, Claude evals, RAG by hand,
  Azure deploy. "Cut first": LangChain rebuild, MCP depth.
- `statement_project/analyze.py`: he wrote `parse_amount` correctly first try (`$`, commas,
  brackets mean negative, `None` on bad input). `load_transactions` bugs: `open("path")` with
  quotes, `row["desc"]` when the CSV column was `description`, `.strip` without `()`, stored the
  raw string amount, called `parse_amount` twice. Style: `is None` not `== None`.
- Learned the **current working directory** rule: relative paths start from the terminal folder,
  not the script folder. Fix: `Path(__file__).parent / "statement.csv"`. Also: `import` loads
  code, it does not change where `open()` looks. Script then printed the right totals.
- AI term map written for him (`ai_term_map.md`, about 35 terms in five groups: basics, LLM,
  knowledge/RAG, action/agents/MCP, frameworks/ops). Advice: learn LLM, token, context window,
  embedding, RAG and agent first.
- He asked what a weight is. His model: "a pivotal point that helps predictability". Corrected: a
  weight is a plain number saying how much an input matters (anchor: a loan score formula
  `0.5*income + 0.3*history - 0.8*debt`). Data sets the values; the designer sets how many.
  More data does not add weights. Overfitting vs underfitting. Weights are a compressed summary,
  not a copy of the data.
- What an LLM is: billions of weights trained to predict the next token. Flow: tokens, numbers,
  attention ("bank" in "river bank" vs "bank statement"), probabilities, pick one, repeat.
  Pretraining vs fine-tuning. Misconceptions cleared: it does not look up a database
  (hallucination), it does not learn from your chat (context window only), tool use is the model
  writing structured text that the host app runs. EF Core anchor: EF follows rules a person
  wrote; an LLM's rules were learned from data.

### Oct 21: Interview news, priorities

- He cleared round 1 of a .NET developer interview at a mortgage company. Round 2 was an
  in-person "system design" round on Saturday Oct 24.
- Decision: **pause the AI roadmap until the interview.**
- Research on that office: for junior hires, "system design" is a paper case study (ER diagram,
  class diagram, simple architecture, SQL, then code), not big-scale HLD.
- He asked whether getting this job means giving up the AI dream. Answer: no. An LLM application
  engineer is a backend engineer who also uses LLM APIs; a job offer in hand beats a plan that
  might work; what really ends the plan is stopping. Don't decide until an offer exists.
- He did not study that evening (admitted next morning).

### Oct 22: Interview prep day (took leave): OOP in C#, properties, first system design

- An interview prep folder was built for him: plan, six C# OOP exercises with 74 checks, 21
  T-SQL questions on a loan-tracker database, four timed case studies, 45 theory flash cards,
  and later about 115 more rapid-fire questions with memory hooks (D-E-T answer method: Define,
  Example, Trade-off; "A PIE" for OOP pillars; "401 = who are you, 403 = I know you, no").
- Advice given: answer flash cards **out loud** before opening the answer. He had only read
  them silently.
- OOP Exercise 1 (encapsulation, `LoanApplication` state machine). His question: "where is the
  encapsulation, everything is public?" Taught: encapsulation hides data, not methods. Public
  methods enforce rules; private setters and a private list hold state. His code did not compile:
  assigned to `=> throw` get-only properties, called `Add` on an `IReadOnlyList`, used
  `IsNullOrEmpty` where blank needed `IsNullOrWhiteSpace`.
- Long run of follow-ups, each answered with an anchor:
  - Property = a get method plus a set method with field syntax; `{ get; }`, `{ get; private set; }`,
    `{ get; set; }` and who can write each.
  - "Outside code" = any code outside the class braces (controller, test, Program.cs). Anchor:
    the Angular page calls the API; it cannot write to the database directly.
  - Why properties over public fields: you can add rules later without changing callers; EF Core
    and System.Text.Json use properties; asymmetric access; interfaces allow properties only.
  - Why `History => _history.AsReadOnly()`: the history is an audit log. Three locks: no setter,
    an interface type without `Add`, and a wrapper so a cast back to `List<T>` fails.
  - His confusion "but it still changes": read-only means read-only for the viewer, not frozen.
    Anchor: a view-only Google Doc. Variable type vs real object type (`object o = "hello"`).
  - Best anchor that landed: `_history` is the **table**, `History` is a read-only **SQL view**
    on it. You insert into the table, not the view.
- OOP Exercise 2 (abstract `Document`, template method). His attempts kept **throwing in the
  constructor** or setter for bad size and bad net pay. Taught: throw for bugs or illegal moves;
  return a message for expected bad user input (a 6 MB upload). Validation goes in `Validate()`.
- His syntax slips that day: `ArgumentsOutOfRangeException`, `nameof(value)` inside a constructor,
  missing semicolons, `path.GetExtension` (case), `ToLowerCase()` (JavaScript name), PascalCase
  local variable, `return` with a value inside a constructor, `Document.Validate()` called like a
  static method, `public override` on a `protected virtual` member (CS0507).
- Extension check: he compared `DocumentType` to the extension list. Then proposed splitting on
  `.`. Taught the traps (dot removed, multiple dots, no dot) and `Path.GetExtension` plus
  `ToLowerInvariant()` (Turkish I problem) or `StringComparer.OrdinalIgnoreCase`.
- "Who calls Validate?" Outside code: tests now, an upload controller in a real app. "Why not take
  the document type from the page?" The page string picks the class once (factory); the server
  owns business rules such as allowed extensions, because anyone can send any JSON from Postman.
- Interview answers drilled: abstract class vs interface (state, constructor, shared code;
  interface for capabilities across unrelated classes); `abstract` vs `virtual` vs `override`;
  runtime polymorphism (virtual/override) vs compile-time (overloading).
- Evening: he said he did not know what system design is at all. Taught a 7-step method:
  clarify, nouns and verbs, ER diagram, class diagram, architecture, present, code. Worked
  example: a leave request system (manager as a self-referencing FK, computed "days left" instead
  of a stored balance, filters in `ON` to keep a LEFT JOIN).
- ER rules: every table has a PK; FK on the "many" side; many-to-many needs a junction table;
  don't store a fact twice; "record/history/track" means one row per event.
- Entity vs service: the entity guards its own data and rules (`Approve()` checks Pending); the
  service runs the process and needs other data (load, check manager, save, notify).
- His first ER design (loan application case): got right that Officer and Document are separate
  tables and status/comment sit on each document. Missed: many-to-many applicants (needs
  `ApplicationApplicant`), officer FK on the wrong table, stored derived columns, no status
  history table, missing amount/address/document columns.
- He asked how people "think" to write code. Taught **comments first, code second** and the
  service shape **Load, Check, Change, Save, Notify**.

### Oct 23: Round 2 question bank, collections, library case, a big realisation

- Collections Q&A he asked for: array contiguous memory and O(1) index, out-of-range exception,
  `Array.Resize` copies, insert/delete O(n), `List<T>` vs `ArrayList` (boxing, casts),
  `IDictionary` vs `Dictionary` (program to an interface), `List.Add` doubling capacity,
  Dictionary hashing, `HashSet`, array vs `LinkedList`, arrays are references, shallow `Clone`,
  jagged vs multidimensional, removing inside `foreach` throws, `Any()` over `Count() > 0`.
- He found system design scary and asked DSA or design first. Answer: design first, it was the
  main part of the round and his least practised.
- Library case ER (his second design): asked five good clarifying questions unprompted and
  **separated Book from Copy** (the key trap). Missed: a `Loan` event table (he squeezed the
  borrower into Copy and Member, pointing at each other), a `Reservation` queue table, stored
  derived values (copy counts, pending amount), and `daysRemaining` which changes by itself.
  New checklist rules: never store a value that changes by itself; if two tables point at each
  other, a table is missing between them. Fine amount is stored because it is a money fact fixed
  at return time.
- Class diagram question: he wanted an interface per table or one abstract base. Taught: entities
  are plain classes; interfaces only at the edges (repository, fine policy, notifier); inheritance
  only for a real "is a kind of" (PremiumMember overrides MaxLoans 3 to 5).
- He did not understand where entity classes "go" or what `_repo` is. Anchor: `DbSet<Application>`
  in the DbContext; the service uses entities, it does not contain them. `_repo` is just a private
  field holding the storage object, passed in through the constructor. Suggested building it
  first with lists inside the service, then moving them into a repository.
- Nerves: he said twice he would definitely blank and lose. Tutor pointed to evidence of
  progress and gave a fixed script to avoid blanking (clarify, nouns, tables, classes, layers,
  comments).
- **Key realisation (his words): using AI for his code most of the time "messed me up"; he wants
  to learn everything himself.** New rule agreed: he types every line of practice code; the
  tutor gives hints and reviews; full answers only when he says "show me".
- He asked for a 50/50 split between fundamentals (DSA, design, SQL) and the AI project. Agreed.
  Also said DSA feels achievable because it is "linear".
- Updated roadmap (PDF from `roadmap/roadmap.html`): 6 h AI project, 6 h fundamentals (2.5 h DSA
  in Python, 2 h design, 1.5 h SQL ladder, SQL hours move to design after week 6). Design path:
  LLD weeks 2 to 4, HLD weeks 5 to 8, LLM system design weeks 9 to 10. Trade-off: December project
  hours drop from 8 to 6. Week 1 slipped to interview prep; FastAPI moved to week 2. Jan 12 kept.
- He remembered wrongly that the Python exercises were done; Level 5 still failed.

### Oct 24: The interview (reported on Oct 26)

- About 40 candidates. An MCQ link first (he scored 6/10, "what is wrong in this request" style).
  Then a paper case: a cab booking system where no two drivers can accept the same ride and no
  rider gets two cabs. He used nouns and verbs, then tables, but felt unsure and "out of place".
- Result unknown at the end of this period.

### Oct 26: Interview debrief, cab booking design, term map quiz

- His paper design had riders, users, bookings, available drivers and a driver queue. Feedback:
  he separated people from the booking (good) and saw that availability is the core (good).
  Confusion came from three words for two people. Clean model: Rider, Driver (with Status),
  Ride (event). "Available drivers" table repeats a status; a queue is an HLD detail.
- The "no two" answer: a conditional UPDATE inside a transaction (`WHERE Status = 'Requested'`,
  check rows affected; 0 means someone else won), plus a unique filtered index that blocks a
  second active ride per driver or rider. Same idea as double-booking a slot. A LocalDB test of
  this was attempted but did not run.
- He said he would have aced it "with three months". Then: "no, let's start the AI engineering
  stuff, we have wasted enough time".
- He read the whole term map ("awesome"). Told: reading is not knowing; quizzed on 8 terms.
  - Token maths wrong: said 3,000 words is about 12k tokens (mixed characters and tokens).
    Correct: about 750 words per 1,000 tokens, so about 4,000. On the re-check he did 750 x 6
    for 6,000 words (wrong again; correct is about 8,000). Rule: tokens are always a bit MORE
    than words. Why it matters: cost, speed and context limits are counted in tokens.
  - Embedding: right idea (semantic search), but one embedding is one vector, not a collection.
  - RAG order: first wrong (database before embedding), fixed on re-check:
    question, embedding, vector database, best chunks, added to prompt, LLM answer.
  - Agent: missed the loop at first, then wrongly put "looping" on RAG. Rule: **RAG is a
    pipeline, an agent is a loop.**
  - Hallucination: good example, but did not say how to catch it. Taught: recompute totals in
    code, structured output with schema validation, evals.
  - Tool use, temperature 0 for extraction, MCP as a standard tool plug: right.
  - Final score about 7 of 8.

### Oct 27: Week 2 starts: venv, first FastAPI endpoints, Pydantic

- He asked the tutor to do Level 5 for him. It was fixed and explained: empty `__init__`, `=+`
  vs `+=`, `withdraw` never stored the new balance, `__repr__` format. Shared lesson: **working
  out a value is not the same as storing it.** Python exercises closed.
- venv setup: he was in Command Prompt, so `Activate.ps1` opened Notepad. Fix:
  `.venv\Scripts\activate.bat`. Quote paths with spaces. `PS C:\>` means PowerShell.
- First endpoints worked: `GET /`, `GET /hello/{name}`, `/docs` Swagger page. He typed them.
- Questions he asked, and answers:
  - "Why a function under `@app.get`?" The decorator only registers the function in a route table
    at startup; the function body runs on each request. A decorator must sit on a function.
    Anchor: `[HttpGet]` on a controller action.
  - "What kind of return is `{"received": ..., "is_expense": ...}`?" A dict that FastAPI turns
    into JSON; `"received"` is just a field name he chose.
  - "How does a class have parameters?" Fields with type hints, not parameters. `BaseModel`
    builds the constructor. `class Transaction(BaseModel)` means inheritance, not a parameter list.
  - He got lost ("idk coding, how would you explain this"). Re-explained: Transaction is his model
    class (a blank form); Pydantic is a library; `BaseModel` gives the model the ability to read
    JSON and check types; FastAPI fills one copy per request. Without `BaseModel`, FastAPI fails at
    startup.
- Pydantic break tests he ran: `"abc"` for amount gave 422; missing field gave 422; `"142.50"`
  gave 200. Taught **lax mode** (it converts text to a number when it can) and strict mode (`Field(strict=True)`).
- Question: where to call `parse_amount`? His answer: before building the Transaction, or it
  gives 422. **Correct.**
- He asked "how does this help AI engineering, what is AI engineering even?" Answer: building
  software around an existing model. Most of the pipeline is plumbing (clean input, trusted
  numbers to check the model against, structured output, a deployable service); the model call is
  about 10 lines. Training models is ML engineering, left out on purpose.
- For the CSV upload endpoint he said "copy paste all the stuff". The tutor wrote `analysis.py`
  and `POST /analyze` (UploadFile, `await file.read()`, `io.StringIO`, `csv.DictReader`) and
  tested it: 9 loaded, 1 skipped, same totals as his script. He did not type this part.
- Handover written for a new chat (week 2 still open).

### Recurring patterns from this period

- Slips he repeats: missing `return`; computing a value but never storing it (`=+`, withdraw);
  not saving the file before running; shadowing built-ins (`sum`, `dict`); camelCase in Python;
  wrong exact names vs the tests; syntax names from other languages (`ToLowerCase`).
- Design slips he repeats: storing derived or duplicated facts; missing event or history tables;
  missing junction tables; throwing in constructors for normal bad input.
- Strengths: good instincts and clarifying questions; `parse_amount` right first time; correct
  reasoning on the Pydantic ordering question; improves fast after one worked example.
- Avoidance pattern: when tired or stuck he asks to move on or asks the tutor to write it
  (Level 5 handed over, `/analyze` handed over), even after agreeing to type everything himself.
- Emotional pattern: strong self-doubt before the interview ("I'll definitely blank"), and
  frustration about "wasted time". Responds well to concrete evidence of progress and a fixed
  script.
- Learning preferences he stated: exactly the Python needed for AI work; C# and EF Core
  comparisons; type the code himself, hints not answers unless he says "show me"; be quizzed and
  told honestly when wrong; short plain explanations; worked examples in his work domain (loans,
  bank statements). Best analogies so far: SQL table vs view, `[HttpGet]`, DbSet/DbContext,
  Postman/Swagger, the Angular page calling the API.

### Open from this period

- `POST /analyze` was written by the tutor; he still has to run it in `/docs`, read `main.py`
  line by line, and say which lines he cannot explain.
- Break `/analyze` with a non-CSV file (expect 500) and return a clear 400 instead.
- First `pytest` test: upload `statement.csv`, assert loaded 9 and skipped 1.
- Push the repo to GitHub with a `.gitignore` for `.venv` and secrets.
- Week 2 fundamentals not started: 5 easy LeetCode problems re-solved in Python, the library
  console app typed by him (lists inside the service first, then a repository), SQL ladder
  levels 0 and 1.
- Library case class diagram and console app never done by him; the cab booking redo from memory
  was suggested but not done.
- Token maths still shaky (last check, 2,000 words to tokens, was asked but not answered).
- Most of the interview prep theory was read, not answered out loud.
- Interview result unknown.
- Week 3 next: first Claude call returning structured JSON that categorises each transaction.
- Roadmap tracking site from `roadmap/roadmap.html` was requested but not built in this period.

---

## Part 2: Oct 28 to Nov 5, 2026 (Week 2 and the start of Week 3)

Context at the start of this period: Python exercises Levels 1 to 5 done. `statement_api` (FastAPI)
works: `/`, `/hello/{name}`, `POST /transactions` (Pydantic `Transaction`), `POST /analyze` (CSV upload),
with `parse_amount` and `total_by_category` in `analysis.py`. Term-map quiz was 7 of 8 (weak spots:
token maths, and RAG = one pass vs agent = loop). An Oct 24 interview paper round asked him to design a
cab booking system where no two drivers accept one ride and no rider gets two cabs. He felt he failed it
on design depth, and that drove a lot of this period.

### Oct 28: Re-shaping the plan, and the tracker site

- Asked "is this plan enough to get interviews?" Verdict given: about 60% for entry-level GenAI roles
  (0 to 3 years). Risks: few junior roles, many applicants, mid-level roles want production LLM experience.
- He has 2 years of experience and wants about 18 to 19 LPA. Advice: that is realistic at product
  companies and global capability centres, which usually run a DSA online test first. IT services pay
  less and ask less DSA.
- Key insight: he already built production AI features at work (an AI assessment of bank statements that
  writes client questions, and an AI transaction categoriser). He knows the work but not the interview
  words. A table mapped his work to terms: prompt caching, context stuffing vs RAG, structured output with
  graceful degradation, LLM classification, guardrails ("the LLM proposes, the code decides"), async job
  queue and state machine, retries, failure isolation and feature flags, model routing, human in the loop,
  observability and cost tracking.
- His real gaps, named: evals (nothing measures if the categoriser is correct), RAG with embeddings and a
  vector DB, the agent loop and tool calling, MCP, Python fluency.
- He argued: interviews he has seen ask basic loops and OOP, not trees or graphs; system design matters
  more; he wants the "fluff words" (Redis, concurrency, idempotency) and to explain his work better.
  Verdict: system design over DSA, 75%. Agreed, but DSA stays at a maintenance level, because higher-paying
  companies still run medium-level online tests.
- He asked to be opposed, not agreed with. Pushback given:
  - 4 hours a night for 11 weeks after work will burn out by week 4. Planned about 3 h 45 min with breaks.
  - "Weekends are extra" is a trap. Saturday 2 hours, Sunday a 45-minute review only. Friday off.
  - DSA as 30 minutes every night, not one block.
  - No buzzword without depth. Rule: every term needs four answers (what it is, when you use it, what
    breaks, the trade-off).
  - Start warm-up applications from Week 8, not Jan 12.
- Decision: new weekly shape, four study nights (5:00 to 10:00) with blocks: DSA 30 min, system design
  70 min, AI project 75 min, "say it out loud" 30 min. Kaizen rules: "minimum day is 30 minutes, never
  zero", "never miss twice". Weeks run Monday to Sunday; Week 2 = Oct 26 to Nov 1; ready date Jan 11, 2027.
- Built and published a tracker site (static HTML/JS, ticks saved in browser localStorage) on his personal
  GitHub. `data.js` holds the plan and later became the source of truth. Added a 9:50 shut-down box:
  "3 lines" and "tomorrow's first step", shown at 5:00 the next night. Lesson: make the first step exact
  ("open the cab SQL and write the UPDATE"), not vague ("study system design").
- Late-night 9:49 request to start a 75-minute block: told to do a 5-minute taste and stop at 10.
  `ERR_CONNECTION_REFUSED` on `/docs` was just uvicorn not running (server only runs while that window
  stays open; activate the venv first; run from the `statement_api` folder).
- Wrote `notes/ai_interview_qa.md`: 25 AI interview questions with short answers (tokens, context window,
  temperature, hallucination, JSON output, RAG, embeddings, chunking, agents vs pipelines, tool calling,
  evals, guardrails, cost and latency). Start with question 13 (agent vs pipeline) and question 1 (tokens).
- Wrote the first race-condition note: "check, then act" gap; C# `count++` from two threads loses
  increments; the cab timeline where both drivers are told "you got the ride" (a lost update).

### Oct 29: Uber map first, then zoom in; async/await

- He asked "should I start big and work backwards?" Verdict 60%. Decision: draw the whole map with boxes
  only (7-step method: requirements, scale, APIs, data model, boxes, scariest moment, deep dive), then
  zoom into one box per week. Week 7 redraws the full design with depth.
- His requirements: list services (GET), request a ride (POST), offer to several nearby drivers, only one
  can accept. Rules: a rider has one active ride; a ride has one driver. Added for him: a driver has one
  active ride; state what is out of scope; non-functional needs (fast matching, bookings exactly right,
  locations only roughly right).
- Scale: he guessed 50,000 ride requests a second. Wrong. Estimate from parts: about 1M rides a day,
  about 12 a second, about 50 at peak. Then he worked out location updates himself: 50,000 drivers every
  4 seconds = 12,500 a second (correct). Locations are 250 times the traffic, so they go to an in-memory
  store, not SQL. "Justify a design choice with a number."
- Taught: store a driver's last known position, overwritten, a few seconds stale is fine (eventual
  consistency). Analogy: `Dictionary<DriverId, (lat, lng, time)>`. Redis with geo commands and TTL; a grid
  (geohash) to find nearby drivers. Split data by how correct it must be: locations roughly right in
  Redis; rides exactly right in SQL with transactions.
- His full flow (geohash, Redis, WebSockets, atomic SQL update decides the winner) was a big jump. Three
  mistakes corrected:
  - "Same server, the faster thread wins at the app layer": drop it. One rule everywhere: the conditional
    `UPDATE ... WHERE Status = 'Requested'`, check rows affected.
  - "Redis caching": here Redis is the in-memory location store, not a cache (a cache is a copy of data
    that lives elsewhere; saying "cache" invites "what about a cache miss?").
  - "Kafka is a notification service": wrong. Kafka is a message log. For about 50 accepts a second a
    simple queue or direct call is enough. Kafka earns its place on the 12,500 location updates.
- API fixes: filters go in the query string (`GET /services?pickup=...`), like `[FromQuery]` vs
  `[FromRoute]`. `POST /rides` returns `rideId`, not `riderId`. Three endpoints still owed (driver
  location, accept, ride status); they were never sent.
- Follow-ups: edge of a geohash cell: search the cell plus 8 neighbours, then sort drivers by real distance
  (correct; voice typing wrote "jiwa"). After accept, delete the driver from Redis: half right. Move them
  from "available" to "busy" so the rider can still watch the cab. Write order: SQL first (truth), then
  Redis; the unique index is the backstop if Redis is briefly wrong.
- He said he still can't write EF Core models and services from a blank page. That became the Saturday
  cab app build track (decided Nov 1).
- Started at 6:00, not 5:00, so DSA got skipped. Warned: DSA is the track that quietly disappears.
  He had done Two Sum the night before.
- `main.py` questions:
  - Q1 `async`/`await`: half right. Right: `await` pauses this function and the server serves other
    requests. Wrong: "it manages deadlocks" (in C#, `.Result` can cause one) and "other worker processes
    continue it". Analogies used: a restaurant waiter who serves other tables while food cooks; a
    microwave (you can't eat before it beeps; you only choose whether to stare at it or wash dishes).
    `await` does not skip a line; lines after it run only when the data is ready. The "someone" finishing
    the read is the operating system plus the disk or network card. Same idea as
    `await SaveChangesAsync()`. Interview line: "Reading the upload is I/O. With `await`, the server serves
    other requests while it waits, instead of blocking a thread."
  - Q2 `content` vs `text`: half right. `bytes` vs `str`; `.decode("utf-8")` = C#
    `Encoding.UTF8.GetString`. He mixed up the file's bytes with compiled code bytes; separated for him.
  - Q4 no `amount` column: wrong. It is not skipped; `row["amount"]` raises `KeyError` (C#
    `KeyNotFoundException`) and gives a 500. Rows are skipped only when the value can't be parsed.
  - Q5 why no `Transaction` model: partly right. Each row is a dict of strings, not a list. The model
    validates a JSON body; `/analyze` gets a file, so rows are read by hand.

### Oct 31: StringIO, breaking the upload, repo push, SQLBolt

- Q3 `io.StringIO`: mostly right. It gives a string the "powers" of a file. Correction: `DictReader` needs
  anything that gives lines one at a time, not only a file. The `csv` module handles quoted commas
  (`"$5,200.00"`).
- Broke `/analyze`: a PNG gives 500 (`UnicodeDecodeError` on decode). A `.txt` gave 200. Tested: a
  1-line file gives a silent 200 with `loaded: 0` (first line is taken as the header); 3 real lines give
  a 500 (`KeyError`). A silent 200 is worse than a crash. The fix for both: check `reader.fieldnames`.
- Pushed the Python folder to a public personal repo. It exposed his employer's name and the interview
  company in two files, used his work Git identity, and committed `__pycache__`. Cleaned and force-pushed
  with his OK; added a root `.gitignore`. Lesson: check the Git identity and scrub names on every personal
  repo.
- SQL ladder Levels 0 and 1: finished SQLBolt lessons 1 to 6. A 4-question recall quiz (SQL Server `TOP`
  vs `LIMIT`, `LIKE` patterns, `INNER JOIN` with a missing row, clause order) and 5 LeetCode SQL 50
  "Select" problems (watch the `NULL` trap in Find Customer Referee) were set. He never reported either.

### Nov 1 (Sunday, about 11:00 to 21:50): CabDemo in LocalDB, locks, indexes

- He asked to start small with tables. That is step 4 of the design, so it became the main catch-up.
  Pushback: Sunday is the rest day; one catch-up Sunday is fine, every Sunday is burnout.
- LocalDB explained: a small developer SQL Server that came with Visual Studio; you create databases inside
  the `(localdb)\MSSQLLocalDB` instance; each database is an `.mdf` (data) and `_log.ldf` (transaction
  log). Also how to set it up from zero (`sqllocaldb info`, SSMS, "Trust server certificate").
- His first 3-table design (riders, drivers, rides): good nullability for `DriverId` and `Status`. Fixes:
  store each fact in one place (remove `RequestStatus` and `RideId` from Riders; the link lives on the
  "many" side); live locations go to Redis; pickup/drop-off are facts recorded at request time;
  `EstimatedFare` NOT NULL vs `FinalFare` NULL; money is `decimal`, never `float`; status list needs
  Completed and Expired, and "Rejected" is a fact about an offer, not a ride. Introduced the state machine.
- His SQL v1 ran but enforced nothing: `INSERT INTO Ride (id) VALUES (1)` worked. Lesson: SQL Server
  columns allow NULL unless you say `NOT NULL`. Fixes: `IDENTITY(1,1)` (picking IDs in code is another
  race), `datetime2` with `DEFAULT SYSUTCDATETIME()`, `UNIQUE` on vehicle number. He chose `int` status
  mapped to a C# enum (1 Requested, 2 Accepted, 3 Ongoing, 4 Completed, 5 Cancelled, 6 Expired), so it
  needs `CHECK (ride_status BETWEEN 1 AND 6)`.
- v2 still missed `NOT NULL` on `rider_id` (the most important column). Taught inline vs named
  constraints (`CK_`, `PK_`, `FK_`, `UQ_` prefixes; named errors are readable), `ALTER TABLE ... ADD
  CONSTRAINT`, and drop order because of foreign keys.
- Mistakes on the way: his insert put values in the wrong columns and left `rider_id` NULL (lesson: always
  list columns in an `INSERT`); `ALTER ... ALTER rider_id` missing the `COLUMN` keyword; `ALTER COLUMN ...
  NOT NULL` fails while NULL rows exist; a multi-row insert with a duplicate fails as a whole statement
  (atomicity). `IDENTITY` never reuses numbers. `SCOPE_IDENTITY()` is like reading `rider.Id` after
  `SaveChanges()`. He called the agent "genius" when it was wrong about duplicates; checking again was the
  right response.
- Conditional `UPDATE ... WHERE id = 2 AND ride_status = 1` with `@@ROWCOUNT`: correct. First driver gets
  1 row, second gets 0. His sentence: "it did not change because we wrote a condition: if it's already
  taken, don't take it." Correct. Added: the app must read rows affected (EF `ExecuteUpdateAsync` returns
  the `int`).
- Two-window race test: window 1 `BEGIN TRAN` + update, no commit; window 2 waited. He saw it live.
  Lessons: the database makes the second writer wait (row lock); after commit the second re-checks the
  `WHERE` and changes 0 rows; long transactions block everyone (never call an external API or the model
  inside a transaction); lock-and-wait is pessimistic, check-at-write is optimistic; two transactions
  waiting on each other is a deadlock (Week 3). He left window 2's transaction open, which later blocked
  reads and let a duplicate active ride in.
- Rules live in the database: code gives the friendly message; the database gives the guarantee, because
  a code check is "check, then act" again. In EF they are written in `OnModelCreating`
  (`HasIndex(...).IsUnique().HasFilter(...)`) and a migration creates them.
- Unique filtered indexes: driver rule on statuses 2, 3; rider rule on 1, 2, 3. His rider index first used
  `IN (2, 3)`: bug, two Requested rides would mean two cabs. Fixed. He said he did not understand what a
  unique index is, so it was rebuilt from zero: index = sorted list (phone book), unique = no repeats
  (like a `HashSet<int>`; his `UNIQUE` vehicle number was already one), filtered = only some rows.
- Why an index is fast: the table is stored in one order (the clustered primary key); `rider_id` values are
  scattered (class register by roll number vs "everyone from Chennai"). B+ tree: 8 KB pages with hundreds
  of keys, root to leaf in 3 or 4 reads, O(log n) vs O(n) scan; inserts can split pages (writes cost
  more); unique check is free on the walk; leaves are linked for range queries.
- How to index in practice: index queries, not tables; read the plan (Ctrl+M: scan vs seek); `SET
  STATISTICS IO ON` for logical reads; composite column order (equality first); `INCLUDE` for covering;
  foreign keys are not indexed automatically in SQL Server; low-selectivity columns are poor; don't
  over-index. A 1-million-row before/after demo was offered for a later session.
- He found a real gap himself: a Requested ride with a driver passed both indexes. Fix: a `CHECK` tying
  status to driver. He said "I didn't get the full part", so it was parked to Monday.
- He said he wants to go "super fast", be "the best of the best", and that interviews only want diagrams,
  not code. Pushback: paper rounds and online tests do ask for code, and he said himself he can't build a
  system alone yet. Decisions:
  - `notes/system_design_questions.md`: 37 questions in 5 levels (tables and data, concurrency,
    reliability, building blocks, full designs), each with a short answer.
  - Saturday "build the cab app in C#" track, weeks 3 to 7: EF Core console app with `AcceptAsync`; a
    two-tasks race test, unique indexes in EF and an idempotency key; Redis in Docker for driver
    locations; an ASP.NET minimal API; an outbox table and worker. Mock 2 presents it running.
- DSA: Contains Duplicate (set, early return, O(n) time and space) correct; rename `singularity` to `seen`.
  Valid Anagram (length check, two count dicts) correct; drop semicolons, use `zip`, `Counter` after the
  manual version. He wanted to skip Group Anagrams as "the same thing". Pushback: the new idea is choosing
  the dict key.
- Work pitch: asked "gimme the answer exactly", got a model 2-minute answer in 5 parts (problem, what I
  built, one hard decision, result, what I'd do better) with placeholders for real numbers. Hard decision:
  send the whole credit policy with prompt caching instead of RAG (it fits, rarely changes; RAG risks
  retrieving the wrong section; switch to RAG if it grows or changes often). Follow-ups: "why background?"
  and "how do you stop it making things up?" (grounding, parsed structure with fallback, human decides,
  code rules override the model). Rule: never invent numbers; say "we" for team work; keep it general
  (no client details or internal names).
- Week 2 honest status: DSA and the "say it out loud" track slipped most; starts at 6 instead of 5.

### Nov 2 (Mon, Week 3 Night 1, a catch-up night): Group Anagrams, the CHECK, the 400 fix, first pitch

- Midday he asked whether building one cab system continuously is the right way. The agent first said the
  plan lacked variety, then checked older plans and corrected itself (it had read the stale
  `roadmap.html`, not `data.js`). Decision: `data.js` is the real plan; the cab app is the continuous
  build and other LLD/HLD cases give variety. Open: later cases (rate limiter, notifications, loan system)
  have no typed build yet.
- He asked that a new agent should "already know everything". Created an always-on rule, a `STATE.md`
  handover file and a `study-plan-session` skill.
- Group Anagrams: correct (sorted string as the key). His complexity: O(m·n log n) (m words, length n),
  correct; say what each letter means. Why a list can't be a key: mutable, so its hash could change (C#:
  changing a field used in `GetHashCode()` after insert). Space O(n·k): correct. Upgrades left:
  `defaultdict(list)`, and a 26-count tuple key with no sort.
- CHECK constraint, explained as a yes/no question the database asks about every row (like a C#
  `bool IsValid(Ride r)` with `||`). Trap: `= NULL` is UNKNOWN, and a CHECK only rejects FALSE, so use
  `IS NULL`. His attempts:
  - v1 `CHECK (ride_status IN (2,3,4))`: wrong; bans whole statuses and never looks at the driver.
  - v2: right idea, but brackets closed the CHECK early and `not null` needs `IS NOT NULL`. He asked about
    5 and 6: either is valid (cancel before or after accept), so part 3 checks only the status.
  - v3 correct: `(1 and driver IS NULL) or (2,3,4 and driver IS NOT NULL) or (5,6)`. He had pasted extra
    text, so it didn't run the first time. He skipped the three tests ("I know what's coming").
- Interview line: "Each rule guards one thing: the unique index guards one active ride; the CHECK guards
  that status and driver agree."
- He said he is nervous, "has a bit of ADHD", and worries interviews will "grill" him. Shown the topic
  timeline (isolation and locking, idempotency, caching, queues, full cab HLD, rate limiter, RAG, LLM
  gateway). Point: each block is short with one goal so he never holds the whole thing in his head.
- 400 fix: Block 3 taught status codes (400 = client's fault, 500 = my bug), validate at the edge, catch
  the specific exception, first automated tests. His attempt: a content-type check `"txt/csv"` (not a real
  type, and content type is client-supplied and unreliable); `allRows in reader` (wrong check, consumes the
  reader, `all(bool)` throws `TypeError`). Given a fill-in-the-blank shape; then indentation errors, the
  column check placed before `reader` existed, unsaved edits (Ctrl+S), and `except Exception` with
  `detail=str(e)` (leaks internals). The agent moved and indented the block on "just move". Result: CSV 200,
  PNG 400, `.txt` 400 naming the missing columns.
- First pitch in his own words: strong problem examples (gambling, a rent spike, unallocated transactions),
  strong hard decision (whole policy plus prompt caching vs RAG, with a real cache hit rate), and a good
  product detail (questions with typed inputs). To fix: about 2 times too long; say Claude, RAG and
  "prompt caching" clearly (voice typing gave "cloud", "rack", "cache prompting"); result numbers were
  confusing ("reduced by" vs "reduced to"); missing "what I'd do better"; prepare "how did you measure
  accuracy?" before claiming accuracy and cost were balanced.
- The question-type part checked against the real code: it is not tool calling. The model returns each
  question as structured JSON with typed fields (yes/no, choice, amount, frequency, date, text); the server
  validates it (known types, limits on options and fields, nesting depth) and falls back to a plain-text
  question if it's malformed; it keeps a budget-item link only if the server sent that item. Line to say:
  structured output, server-side validation, fallback, the model can't attach an answer to the wrong row.
  "What I'd do better": an eval set early, scored on every prompt or model change.

### Nov 3 (Tue): missed

- He slept through the afternoon and missed Week 3 Night 2. Rule applied: one missed night is fine, never
  two in a row. At 2 AM he wanted to clear the backlog; told to sleep or do 30 minutes at most.

### Nov 4 (Wed, Week 3 Night 2, studied at the office): two speeds, the teacher deal, parking lot grill

- `except` fix: `except (UnicodeDecodeError) as e` with "utf-8 decoding failed". Right exception. Fixes:
  no brackets, drop `as e`, write a user message, not a developer one. Final message is user-friendly.
- `pip install pytest` went into global Python (no `(.venv)` in a PowerShell prompt). Explained: pytest =
  xUnit/NUnit, pip = NuGet, venv = the project's own package folder; PowerShell uses `Activate.ps1`.
- He asked why Python under "extreme pressure". Answer: AI SDKs and tools are Python-first, most LLM job
  ads ask for it, and it is fastest for DSA. He doesn't need deep Python, only enough to build an API, call
  a model, parse JSON, test, and solve easy DSA. Python for the AI project, C# for the cab app.
- Roles to target: AI Engineer / GenAI Engineer / LLM Application Engineer at product companies, startups
  and capability centres (main); backend with AI features at fintech or lending (strong extra); .NET plus
  Azure OpenAI roles (backup; most ads want 3+ years). Avoid ML Engineer / Data Scientist, Prompt Engineer,
  LLMOps.
- He said we are "hovering over a small cute bubble" and that terms alone would get him hired. Verdict:
  about 60% right on pace, 40% chance for terms-only. Evidence: the 400 fix took from Oct 29 to Nov 4 and
  20 minutes went on venv. But "how did you test it?" is a common AI question, and terms fail the second
  follow-up. Decision (he chose it), "two speeds":
  - Breadth first: one "what to say" page per topic in `notes/what_to_say/`: 1 LLD method and parking lot,
    2 library LLD, 3 AI engineer core, 4 concurrency and data, 5 HLD method and building blocks, 6 cab
    booking HLD, 7 rate limiter and notifications, 8 project and work stories. Target about Nov 16.
  - Builds stay short: he types the logic (queries, services, tests); the agent does the plumbing (venv,
    installs, config). Stuck 10 minutes: "show me".
  - Idempotency and retries folded into page 4; delivery guarantees dropped as a separate night.
- He asked for an honest review ("am I inconsistent?"). Given with evidence:
  - Main problem: re-planning mid-week (5 plan debates in 8 days: Oct 28, Oct 29, Nov 1, Nov 2, Nov 4).
  - Late starts and a missed night; small friction turns into big doubts; fear shaping the plan.
  - Good: he shows up, learns fast by doing, finished real things.
  - Agreed rule: plan changes only at the Sunday review; doubts go to a "For Sunday" list.
- He admitted he is scared of DSA beyond arrays: recursion, trees, harder topics (fine up to binary search).
  Gentle ramp proposed: sum a list, reverse a string, factorial, then a tree's max depth; watch the call
  stack on pythontutor.com; watch the NeetCode video first, solve the next day. Analogy: recursion is a
  manager handing a slightly smaller copy of the task to a copy of himself.
- He wants to be a "jack of all trades" (about 70 to 80% DSA and design). Agreed, plus one deep thing (his
  work AI features and the project). External roadmaps (NeetCode, awesome-low-level-design, System Design
  Primer, roadmap.sh AI Engineer) are content inside this plan, not a replacement.
- He asked for a strict guru-style teacher (a Mahabharata teacher-and-student reference): criticize
  directly with evidence, give orders not menus, praise only finished work, end each session with a
  verdict in STATE.md. His side: start at 5:00, do the task, send doubts to Sunday.
- He loved the parking lot page and said the best way is "build or read, then get grilled".
- Parking lot grill, round 1:
  - Q1 clarifying questions: 7/10. Good: asked before drawing, assigned spots for an office, passes,
    display. Missed: size (floors, spots, entrances), payment and when, who parks, closing with a scope.
    Interviewer answers given: 3 floors of about 100 spots, 2 entrances and 1 exit, bikes and cars (a bike
    may use a car spot), employees with monthly passes, visitors with tickets paying hourly by card or UPI,
    a display board at each entrance, overstay alerts out of scope.
  - Q2 classes: 4/10. Missed `ParkingSpot`, scoped out the pass the interviewer had just given, no
    relationship words ("has many", "is a", "references", "uses"). Good: payment interface with a reason.
    Taught order: structure, then what moves through, then money.
- Correction later that evening: the plan is too big for his real evenings. He has never finished a
  planned night; real evenings give about 2 to 2.5 hours. The "late start" criticism was withdrawn (he
  was still at work and stayed to study). Proposal for Sunday: 2 must-dos per night (one 60-minute main
  block plus 30 minutes DSA, talk practice 10 minutes inside), measure real hours for a week, move the
  goal date 2 to 3 weeks if needed.
- He asked where system design normally starts. LLD: OOP, SOLID, a few patterns, then parking lot,
  library, vending machine, elevator. HLD: basics, databases, building blocks, then URL shortener, rate
  limiter, notifications, news feed, chat, Uber. He started HLD with one of the hardest problems (Uber)
  because of the Oct 24 round, which is why it felt deep and slow; the missing piece is building blocks.

### Nov 5 (Thu, about 14:06 to 16:42): parking lot grill finished, MCP, Top K Frequent

- MCP question ("why MCP if we already have an API?"): mostly right, MCP is usually a thin layer over an
  API. It adds: tools that describe themselves to the model (`tools/list` with names, descriptions and
  input schemas, chosen at runtime); a small, limited set of actions; one standard connection and sign-in.
  It solves the N apps x M APIs integration problem (USB analogy). It can also wrap things with no web API
  (a local database, files, a browser). Line: "MCP does not replace the API; it is a standard plug that
  lets any AI app find, understand and call it within limits."
- Q2 retry: he froze ("way above my level"). Saying "I don't know" instead of peeking was right. Reframe:
  classes are his EF entities, relationships are foreign keys and navigation properties. Method taught:
  - List the nouns. He found almost all; missed card and UPI.
  - Nouns become classes (tables), details become fields (columns), kinds of a thing become an enum or a
    type field, verbs become methods on the class that does the action. He first said nouns become
    columns: corrected.
  - Data-only differences become an enum (`VehicleType`); behaviour differences become an interface with
    classes (`IPayment`: `CardPayment`, `UpiPayment`). Name the class after what the system manages
    (`ParkingLot`, not "building"). No `Employee` class: the gate reads a plate, so `MonthlyPass` (plate,
    start, end). He added RFID himself, a good real-world touch (vehicle identification could be its own
    interface).
  - Pricing and payment are separate jobs (`IPricingStrategy` decides the amount; `IPayment` collects it),
    the S in SOLID.
  - Full retry: 7/10 (from 4). Good: entry and exit flow; "a bike can use a car spot depending on traffic"
    is a spot allocation strategy (`ISpotAllocationStrategy`). Still: told a story instead of naming
    classes; ticket needs entry time; ticket doesn't need the floor (the spot knows it; normalization);
    never said "a floor has many spots"; display board left out.
- Q3 concurrency (two entrances, one spot left): 5/10 first ("locked at the database, then notify via
  Kafka"). Fix: name the mechanism (conditional `UPDATE ... WHERE IsFree = 1`, check rows affected); the
  loser knows it lost from 0 rows, no notification needed; Kafka can't prevent the race. Retry: 8/10 (show
  the spot to both, reserve atomically, 0 rows means taken, try another spot or say full). Still put Kafka
  in for a waitlist; rule: name the simplest tool that works and say when you'd need the bigger one.
- Q4 patterns: he said "I don't know what design patterns are" and that a Singleton `ParkingLot` is good
  because it's used everywhere (the common wrong answer). Taught: a pattern is a named, proven fix for a
  common design problem. Strategy (pricing, allocation, payment), Factory (create the right `IPayment`),
  Observer (display board listens for spot events), Singleton (one static instance). Singleton pattern is
  bad here: hard to test, hidden dependencies, breaks with a second office. Instead: one instance through
  DI (`services.AddSingleton<ParkingLot>()`), and it must handle concurrent threads. Retry: 6/10. Right conclusion, mixed-up reason:
  DI lifetime depends on where state lives; state in the database means the service can be scoped like any
  EF service.
- He asked mid-grill "are we deviating from the plan?" Answer: no, this was the planned task; it ran
  about 1 h 40 instead of 10 minutes because two real gaps appeared.
- Q5 EV charging extension: 6/10, raised to 8/10 after his follow-up. Corrections: prefer an `IsElectric`
  field or spot feature over a new vehicle enum value; don't create a separate `ChargingSpots` table that
  duplicates `ParkingSpot` (add `HasCharger`, or a `Charger` table referencing the spot if chargers have
  their own data); charging cost is behaviour (`EvChargingPricing` strategy) and the rate is configuration,
  not an enum (an enum needs a redeploy, which is what he wanted to avoid). Adding a column with a default
  is a low-risk, additive migration. Say what doesn't change (lot, gates, ticket, payment): Open/Closed.
- Grill result: about 7.5/10 overall. Three lessons for every LLD answer: say class names and relationship
  words, name the simplest tool, say what doesn't change.
- Top K Frequent: first he tried to only describe the approach (count with a dict, sort by count, take k).
  Approach correct, but told to write it: in a DSA round, a described approach earns almost nothing. His
  complexity "O(n)": wrong, the sort makes it O(n log n); O(n) needs the bucket trick. His code was
  correct (`freq.items()`, `key=lambda item: item[1]`, `reverse=True`). Review: use `get` not
  `setdefault`; don't reuse `freq` for a list of pairs; use `[num for num, count in pairs[:k]]`.
- Stopped at 16:42 for the gym and lunch, skipping `test_main.py` again. Verdict: good session, stayed
  with hard questions and improved on every retry; slip: `test_main.py` put off since Oct 29.

### Patterns across this period

- Repeated mistakes: reaches for buzzwords (Kafka, "Redis caching") where a simple mechanism is enough;
  tells a story instead of naming classes; forgets "what doesn't change"; gives complexity for only part of
  the work; forgets `NOT NULL` and exact SQL syntax (`AND`, `COLUMN`, `IS NOT NULL`, brackets); unsaved
  files; wants to describe code instead of writing it.
- Avoidance: `test_main.py` deferred five times; DSA slips first when nights run long; skipped the CHECK
  tests; scared of recursion and trees.
- Re-planning mid-week is his biggest time sink; now banned until Sunday.
- Strengths: learns fast by doing (the two-window lock test made it click), says "I don't know" honestly,
  improves sharply on retries, finds real gaps by trying to break his own rules, real production AI work
  to talk about.
- Learning preferences stated: type the logic himself, hints before answers, a "what to say" page then a
  grill, C# and EF Core comparisons, honest pushback, voice-typed messages (read for intent), no time on
  setup that interviews don't ask about.

### Open from this period

- `test_main.py`: two pytest tests (CSV gives 200 with `loaded == 9`, `skipped == 1`; bad bytes give 400),
  then commit and push. File exists but is empty; pytest is installed in the venv.
- Dirty-read demo (`READ UNCOMMITTED`, two windows) and questions 13 and 14 in the question bank; then
  isolation levels, optimistic locking (`rowversion`) and pessimistic locking (`UPDLOCK`), deadlocks.
- Re-record the work pitch in the 5-part, 2-minute shape with real, clear numbers; get the numbers at work.
- First Claude "hello" call with the key in `.env`, then the categorise endpoint (Week 3 AI project).
- DSA: re-solve Two Sum from memory; Top K Frequent bucket version (O(n)); Product of Array Except Self
  and the rest of Week 3; the recursion ramp before trees.
- The C# library console app (Week 2 LLD), and the first Saturday cab app build (EF Core, `AcceptAsync`).
- What-to-say pages 2 to 8 (only page 1, parking lot, is written).
- Cab design leftovers: the 3 missing endpoints; the drawn accept-ride timeline; the 1-million-row index
  demo; the skipped CHECK tests.
- SQL: the 4-question SQLBolt recall quiz and the 5 LeetCode "Select" problems (never reported); Level 2
  (aggregation) next.
- For the Sunday Nov 8 review: shrink nights to 2 must-dos and measure real hours; resume v1 now instead of
  Week 11; the recursion ramp; check the two-speed pace; whether later design cases get a typed build.

---

# Study history, part 3: Nov 9 to Nov 26, 2026

Context carried in from before Nov 9:
- Nov 7: `test_main.py` for `statement_api` was finally written (it was put off from Oct 29).
  One test failed because it expected `skipped == 0`. The CSV has one bad amount row, so the right
  result is 9 loaded and 1 skipped. The test was wrong, not the code. Lesson: a test checks the
  behaviour you want, and here skipping the bad row is a feature.
- pytest discovery was taught: files named `test_*.py` or `*_test.py`, then functions that start
  with `test`, and `Test...` classes with no `__init__`. C# comparison: xUnit finds tests by the
  `[Fact]` attribute; pytest finds them by name. A typo like `tset_` hides a test with no error.
- His answer to "would `main_tests.py` be found?": right result (no), vague reason. The correct
  reason is that `_tests` (with an s) matches neither pattern. Interview habit: name the rule,
  then apply it. The second quiz question (why `client = TestClient(app)` at the top is not run)
  was never answered.
- Nov 8 (a Sunday) decision: the C# Saturday build became two small CRUD APIs. Build 1 is
  `/riders` on the CabDemo database, with help. Build 2 is a `Books` API, alone, no hints. Later,
  `POST /rides/{id}/accept` on Build 1 with the conditional update turns it into the cab app.

### Nov 9: Product of Array Except Self (Build 1 setup declined)

- He started at 9:08 PM (planned 5:00). He had spent the evening on remote setups, local models
  and guardrails.
- The agent scaffolded the Build 1 project. He said "I don't want you to build it, I want to do
  it myself tomorrow". The agent deleted the scaffold. Preference recorded: he types the setup
  of builds himself too, not only the logic.
- He asked for LeetCode instead. Problem: Product of Array Except Self (LeetCode 238, medium).
  Hints given in steps: brute force first, then "left product times right product", then a
  prefix pass and a suffix pass, then the bonus of no second list.
- He pasted the answer at 12:31 AM ("sorry was asleep"). Right, and optimal: prefix pass into
  `answer`, then a right-to-left pass with one `suffix` number (he did the bonus).
- Clean-ups: `answer[0] = 1;` is not needed, and no semicolons in Python.
- Weak spot: he did not state the complexity. Correct: O(n) time (two separate passes, not
  nested), O(1) extra space; the output list does not count. Interviewers expect that last point.

### Nov 10, 12:34 AM: career timing talk

- His brother's advice: take the hike due in Dec or Jan, stay about 3 months after it, then switch
  between March and June 2027, aiming at large MNCs.
- Agent's view: the advice is good. In India, offers are a percentage on top of current CTC, so a
  higher base helps. Keep "interview-ready" as the target, use Jan and Feb interviews as practice,
  and make the real switch in March to June.
- Pay facts given: 25 to 26 LPA is not realistic at the Big 4 or IT services firms at his level.
  It is realistic at GCCs (global capability centres, especially bank and fintech ones) and at
  product companies. Main role titles to target: AI Engineer, GenAI Engineer, LLM Application
  Engineer. Backup: .NET plus GenAI (Azure OpenAI, Semantic Kernel) roles.
- What decides it: passing medium DSA, LLD and HLD at about 7/10, and an AI project with real
  numbers (eval accuracy, cost) on top of his work AI features.

### Nov 10, 2:05 PM: LangChain interview questions

- He asked what interviewers ask about LangChain. A 15-question list was given in 5 groups:
  basics, RAG, agents and tools, production, and trap questions.
- Key teaching points:
  - LCEL: steps joined with `|` (`prompt | model | parser`); each step is a Runnable with
    `invoke`, `batch` and `stream`. C# comparison: chained LINQ methods.
  - Structured output: `with_structured_output(PydanticModel)`. He already does this by hand with
    JSON from Claude at work.
  - Vector store vs retriever: the store holds vectors; the retriever is the interface that returns
    documents (similarity, MMR, metadata filter).
  - Bad retrieval fixes: check chunking, hybrid search, reranker, metadata filters, an eval set.
  - Chunk size: start around 500 to 1000 tokens with 10 to 20% overlap, then measure.
  - LangGraph: an agent as a graph with shared state, loops, branches, human approval and
    checkpoints. Memory today means LangGraph checkpointers.
  - LangSmith for traces and evals. Cost levers: prompt caching (his 84% cache hit rate at work),
    smaller models, streaming, batching, step and token limits.
  - Trap questions: "when would you NOT use LangChain?" (a simple single-provider flow, where the
    SDK is clearer) and "did you use it at work?" (honest: direct Claude API calls, and why).
- LangChain is planned for a later week. Order given: do not spend the night on it; Build 1 first.

### Nov 10, night (started 9:27 PM): Build 1 partial, feature story, eval words

- Second night in a row starting after 9 PM. The goal was cut to "`GET /riders` returns real rows".
- He asked for a pass because he stayed late building AI features at work (an AI agent that now
  asks the applicant for a supporting document when an answer needs proof, and an AI chatbot for
  an internal assessor app). Verdict: partial pass. Real production AI work is his strongest
  interview material, but only if he can explain it, and it does not replace the plan.
- Build 1 state found: he had made a controller-based Web API (fine, it is the style he knows)
  with two controllers returning hardcoded strings, a joke controller to delete, and no EF Core
  package, no `Rider` entity and no `DbContext`.
- Trap taught for Build 1: a `DbSet` named `Riders` makes EF look for a table `Riders`, but the
  table is `Rider`. Fix with a `[Table]` attribute or a line in `OnModelCreating`.
- At 9:57 PM he asked for LeetCode instead of the 2 set tasks. Refused; he was told to write a
  3-line feature story (what, why, how you'd measure it). He said he didn't understand, so he got
  a fill-in template.
- His spoken answer: what and why were clear and concrete (example: "I've repaid that loan" needs
  a bank closure letter or a statement; before, the agent only wrote a note for the assessor to
  confirm). The measurement part was weak ("verify the questions" is not a measure).
- Correction and new terms: label past cases where a document was really needed (an **eval set**),
  run the agent on them, and check **recall** (did it ask when it should?) and **precision** (when
  it asked, was it right?). In production, also track fewer assessor follow-ups. He came up with
  the history-based idea himself; he now has the words for it.
- Verdict: good story once framed; wrong: late start, the EF package and `Rider` class not done,
  and reaching for LeetCode instead of the build.

### Nov 11, morning: job applications, honesty line, and the gap list

- He asked the agent to rewrite his job-site profile and apply to AI engineer roles (2 to 4 years,
  Pune, Bangalore, Hyderabad). Role types applied to: GenAI Engineer, LLM Engineer, AI Engineer
  roles at service companies. Model-training (PyTorch) and data-engineering roles were skipped as
  a poor fit. This went against the plan (changes only on Sunday) and was logged for Sunday.
- The agent refused to list LangChain, LangGraph, vector databases, ML fundamentals or deployment
  as finished skills, and refused to enter "2.5 years of GenAI/agentic AI" in screening answers.
  It entered total experience truthfully and the real, shorter number for AI-specific fields.
  Reason given: interviewers ask about every listed skill, and background checks compare dates.
  The honest way to earn LangGraph on the profile is to build one small LangGraph agent first.
- He asked "what do I lack to actually get the job?" The gap list, most costly first:
  1. Real numbers from his own work (volume, time saved, how often the categoriser is right).
  2. Evals: a 30 to 50 case test set, run the model, count right and wrong (precision, recall).
     This is his biggest gap; he froze on "how did you measure it?" on Nov 2 and Nov 10.
  3. A RAG pipeline he typed himself: load, chunk, embed, store, retrieve, answer with sources,
     then evaluate retrieval.
  4. An agent with tool calls in code: a loop that calls the model with tools, runs the tool,
     feeds back the result, and stops; then the failure cases (bad tool output, loops, cost caps).
  5. Saying it out loud: he knows more than he can explain under follow-up questions.
  6. Finishing: he had never finished a planned night; tests took 9 days; Build 1 had no DbContext.
- Where he stands by interview round: project deep dive has strong material but a too-long pitch
  with blank numbers; LLM fundamentals are mostly recognition, not explanation; Python is
  beginner level; DSA easy is fine, medium is shaky; system design boxes are fine, depth is about
  7.5/10 (he tells a story where he should name classes, and reaches for Kafka where a
  conditional update is enough).
- Conclusion: no new plan is needed; he needs to do the one he has.

### Nov 12 to Nov 15: missed

- He missed these days for a family emergency of a friend. The agent treated this as life, not
  a slip.

### Nov 16: voice-agent idea, orders for Build 1

- He proposed a voice agent to make a friend's course-sales calls cheaper. Verdict: a real idea,
  about 35% chance if started now. Against it: no plain Claude call yet, Build 1 still open, a
  phone bot is a new stack (audio, phone line, turn timing), and calling students needs consent.
- Decision: moved to the Sunday list. The Nov 4 rule (plan changes only on Sunday) stands.
- Orders: Longest Consecutive Sequence (use a set, do not sort), then Build 1 (delete the joke
  controller, add the EF Core SQL Server package, `Rider` class, `DbContext`, `GET /riders`).
- No study work is recorded between Nov 16 and Nov 19.

### Nov 19: side quests verdict, Longest Consecutive Sequence, Build 1 GET all

- At 4:14 PM he pitched more side quests: making videos with Claude, content creation, helping a
  friend design a configurable app, and taking interviews at work ("I know the questions").
  Verdict: about 20%. Side quests are fine only while the main quest moves, and it had not moved
  since Monday. "I know the questions" is not a recorded pitch. Logged for Sunday.
- Longest Consecutive Sequence, pasted 5:39 PM:
  - Version 1 (his "brute force"): a hand-written two-loop sort, then one scan. Works, but the
    sort is O(n²) (a library sort would be O(n log n)), and an empty list returns 1 instead of 0.
  - Version 2: a set, and a run starts only where `i - 1 not in allvalues`. Right algorithm; the
    start check is his own idea. Fix: start the counter at 0 and drop the `min(..., len(nums))`
    workaround.
  - Correct complexity: O(n) time (each number starts the inner loop at most once overall), O(n)
    space. He did not state it himself.
- He asked "what else is pending?" Answer at that point: the AI project had not started (no Claude
  call yet), only page 1 of the "what to say" pages existed, the rest of Build 1 CRUD, the pitch
  re-record, the Sunday review (not done since Nov 8), and small leftovers (Two Sum from memory,
  the C# library console app, SQL Level 2, Top K bucket sort, Valid Palindrome O(1) space).
- He asked what "add the EF Core SQL Server package" means. Taught: EF Core is not part of
  ASP.NET; it is a NuGet package (like `pip install`). `Microsoft.EntityFrameworkCore.SqlServer`
  brings EF Core plus the SQL Server provider. `dotnet add package ...`, check the
  `PackageReference`, then `dotnet build`.
- Build 1 result (he typed every part): deleted the joke controller, added the package, `Rider`
  with `[Table("Rider")]`, `CabDbContext`, `AddDbContext` in `Program.cs`, and a `RidersController`.
  `GET /api/riders` returned 200 with the two riders from the database. Open since Nov 8.
- Review points: use `async` with `ToListAsync`; inject the `DbContext` through the constructor,
  not `[FromServices]`; delete `WeatherForecast.cs` and the leftover hardcoded controller.
- Verdict: real work done; wrong: four side quests before starting, Mon to Wed with no study,
  and the build started at 6:27 PM instead of 5:50.

### Nov 21, late night: AI dictionary, Two Sum II

- 11:27 PM. The Saturday 10:00 AM slot was missed; nothing done since Thursday. Order: a 25-minute
  minimum day on `GET /api/riders/{id}`.
- He asked for "all the AI buzzwords". The agent wrote `notes/ai_dictionary.md`: about 200 terms
  in 12 groups, one plain line each, with a star on terms interviewers ask. It adds to the older
  45-term `ai_term_map.md`. New terms named: context engineering, agentic AI and workflow vs
  agent, A2A, semantic cache, LLM gateway, LoRA, quantization, MoE, LLM-as-a-judge, indirect
  prompt injection, Semantic Kernel (his C# bridge).
- "The 20 to master first": token, context window, temperature, hallucination, system prompt,
  structured output, prompt caching, embedding, vector database, chunking, RAG, hybrid search,
  reranker, tool calling, agent vs workflow, MCP, evals, precision and recall, guardrails, prompt
  injection. For each he must give a 2-sentence answer plus one example from his own work.
- Criticism: reading a dictionary feels like progress but is not building. Same pattern as the
  side quests.
- He then asked for LeetCode instead of the endpoint. Allowed, because the minimum-day rule names
  one DSA problem, on condition that `GET /api/riders/{id}` moves to 9:30 AM Sunday (third move).
- Two Sum II (sorted input, LeetCode 167): correct and optimal in 16 minutes, first try. Two
  pointers from both ends, `start < stop`, 1-based indexes.
- Clean-ups: last `elif` becomes `else`; no brackets around conditions; `return [-1, -1]` is not
  needed because one answer is guaranteed.
- Skipped again: complexity (O(n) time, O(1) extra space).
- Proof question "why can you drop `numbers[stop]` when the sum is too big?" His answer ("the stop
  value could be larger than the sum") was half right with the wrong reason. Counterexample:
  `[2, 3, 4]`, target 5. Correct reason: `numbers[start]` is the smallest partner left; even with
  it the sum is too big, so every pair with `numbers[stop]` is too big.

### Nov 22 (Sunday): GET by id, and the Sunday review

- He started at 12:49 PM (promised 9:30 AM). He claimed he "woke up early and finished", but the
  file was saved at 1:06 PM. The agent now checks files before logging.
- `GET /api/riders/{id}`: works; `/api/riders/1` returns 200 and `/api/riders/99` returns 404.
  Open quiz, never answered: why use `FindAsync` and not `FirstOrDefaultAsync`?
- Sunday review decisions (first review since Nov 8; all written into `data.js` and STATE.md):
  1. Night size: he kept the full 4-block night (agent recommended 2 must-dos).
  2. Start time: he kept 5:00 PM.
     Condition on both: if he finishes fewer than 3 of 4 nights in the week of Nov 23, the next
     Sunday switches to 2 must-dos with no new debate.
  3. Applying: stop mass applying. From Week 8, at most 3 roles a week that he would accept, and
     only after the pitch is recorded.
  4. Side quests: the Week 8 agent becomes a text agent for the friend's course firm (qualify a
     lead with tools, eval with 5 test leads). Voice waits until after the goal date. Content:
     one optional short Sunday video of him explaining that week's topic. The friend's app stays
     outside study hours.
  5. Goal date moves from Jan 11 to Feb 1, 2027. Weeks 3 to 12 moved 3 weeks later: Week 3 starts
     Mon Nov 23, Week 12 ends Jan 31. Reason: he was 2 weeks behind, and there was no buffer.
     The real job switch is still March to June 2027.
  - Saturday builds: Week 3 Saturday is Build 1 CRUD (POST, PUT, DELETE left). Week 4 Saturday is
    Build 2 (`Books`, alone) and then `POST /rides/{id}/accept`.
- Verdict: good, the endpoint and all five decisions in one sitting; wrong, 3 h 19 min late and
  the "woke up early" claim.

### Nov 23: missed night, start ritual explained

- First message at 10:02 PM: "what is a start ritual". Nothing was done; the SDK was not installed.
- Taught: the start ritual is 5:00 to 5:10. Read the "next step" written at the end of the last
  night (Tonight tab on the tracker site), then 5 flashcards from `ai_term_map.md`, each said in a
  sentence out loud. Like a gym warm-up: same every night, no decisions.
- Under the Nov 22 condition, Tue, Wed and Thu now all had to be full nights.

### Nov 24: 3Sum, complexity rule, Container With Most Water, page 2, first Claude call

- 3Sum, pasted 12:33 AM ("that was a bit hard"): correct. Sort, fix `nums[i]`, two pointers;
  `break` when `nums[i] > 0`; skip repeated `nums[i]`; after a match move both pointers and skip
  their repeats. He confirmed he wrote it himself (brute force and optimal).
- Complexity was skipped for the third time. Correct: O(n²) time, O(1) extra space not counting
  the sort and the output. Detail for interviews: `sorted()` makes a new list, and Python's sort
  can use O(n) memory, so say "O(1) extra, not counting the sort and the output". His later
  statement (brute O(n³), optimal O(n²), space O(1)) was right.
- **Preference he stated:** "when I paste something, ask follow-ups to verify the complexity; I
  know it, I just forget to add it." Now a rule in `.cursor/rules/study-plan-context.mdc`: on
  every pasted solution, first ask him for time and space complexity and why, then confirm or
  correct. Do not state it first.
- Container With Most Water, 3:38 PM: brute force O(n²)/O(1) and two pointers O(n)/O(1), both
  right, and for the first time he gave the complexity without being asked.
- Proof question "why move the shorter side?" His answer ("we need the bigger end") was half
  right: he knew what to keep but not why it is allowed. Correct reason: the short wall sets the
  height; moving the tall wall shrinks the width and the height cannot grow, so every other pair
  with the short wall is worse. Same idea as Two Sum II: drop what can't be in a better answer.
- He asked when the full CRUD app happens: Saturday Nov 28 (POST, PUT, DELETE on `/api/riders`),
  then Saturday Dec 5 (Build 2 `Books`, alone, then the accept endpoint).
- What-to-say page 2, `notes/what_to_say/02_lld_library.md`, was written by the agent. He said
  he didn't remember the Nov 6 library work, so the page restarts it from zero. Content:
  - Questions to ask: member types, limits, many copies of one book, fines, reservations.
  - Key idea: **Book vs BookCopy**. You borrow a copy, not a title. Most candidates miss this.
  - One `Member` class with a `MemberType`, plus a borrow policy and a fine policy (Strategy);
    `Loan` with a stored due date; `Reservation` with Observer to notify the next person; a
    repository for tests.
  - Concurrency: two members grab the last copy; fix with the same conditional update and
    rows-affected check as CabDemo.
  - A 60-second version and 5 grill questions.
- First Claude call (`statement_api/hello_claude.py`). The agent installed `anthropic` and
  `python-dotenv` and made a git-ignored `.env`; he typed the call. Model `claude-haiku-5-5`.
  - First try had 4 bugs: model ID with a dot instead of dashes; `max_tokens` inside the message
    dict (it is an argument of `create`, with an underscore); `"message"` instead of `"content"`;
    `response.content[0]` may be a thinking block with no `.text`. Missing: `load_dotenv()` and
    printing `response.usage`.
  - Second try: fixed the model, `max_tokens` and `content`, and he switched to streaming on his
    own (`text_stream` only yields text, so it also avoids the thinking block). Still open then:
    no `load_dotenv`, `max_tokens=100000`, `get_final_message()` outside the `with` block
    (C# comparison: read the value inside the `using` block).
  - Quiz "why stream?": right. The SDK refuses a non-streaming call with a huge `max_tokens`
    because it could run over 10 minutes. But the real fix is a sensible cap (about 500);
    streaming's real use is showing text as it arrives.
  - Quiz "why are input tokens more than your word count?": half right ("a token is 4 letters").
    Correct: words split into pieces, punctuation counts, and the API wraps messages in role and
    format tokens. Measure cost from `usage`, not word counts.
- At 5:05 PM he asked for the rest of the night as files. The agent wrote `notes/tuesday_nov24.md`
  with blank answer lines for each block and sent him a PDF of it.

### Nov 25: Claude call finished, `categorise.py` debugging

- First message 6:59 PM. Nothing from the night note was filled in; `hello_claude.py` was
  unchanged; no `categorise.py`. The 3-of-4 condition was at risk (Mon missed, Tue partial).
- He asked the agent to make the 3 small `hello_claude.py` fixes (accepted as plumbing, since he
  wrote the call). It ran: 40 input tokens, 69 output tokens. Teaching points: about 25 words
  became 40 tokens (word pieces plus message format), and the model said "Claude" but not its
  version. Never trust reply text for facts your code can read (`final_message.model`).
- `categorise.py` (Claude puts the 10 statement transactions into categories). Bugs and lessons,
  in order:
  - Relative path failed: paths resolve from the terminal's folder, not the script's. Fix
    (given, as plumbing): `Path(__file__).parent.parent / "statement_project" / "statement.csv"`.
    C# comparison: `AppContext.BaseDirectory` and `Path.Combine`. He then left out the second
    `.parent` and said "the path is still wrong". Lesson: read the path in the error message first.
  - Missing `max_tokens` (same bug as Nov 24).
  - `'ThinkingBlock' object has no attribute 'text'`: `response.content` is a list of blocks
    (C#: `List<ContentBlock>`); keep the block whose `type` is `"text"`. `max_tokens` also counts
    thinking tokens, so a tight cap can cut off the answer.
  - The prompt contradicted itself ("reply only with the category word" and "in JSON with the
    whole transaction"). Claude chose JSON in ```` ```json ```` fences, so the check
    `text in categories_allowed` failed and every row got `None`. The screen looked right only
    because of `print`. He said "it's perfect"; the agent ran it and showed it was not.
  - Rows were thrown away: `reader` returned after the file closed. Collect rows in a list.
  - Key lesson: the model gives one small answer; your code builds the structure
    (`json.dumps(rows)`). That is the "structured output" point.
- 8:32 PM: he said Claude got all 10 right "without the column". True by eye, but the code did not
  know it. Remaining fixes:
  - Batch all 10 transactions into one call as a JSON list (one call per row costs 10 times the
    latency and repeated prompt tokens at work volume).
  - Ask for "only a JSON array, no markdown", and still strip fences in code (first `[` to last `]`).
  - Keep the real category from the CSV, compare, and print "10 of 10 correct". That is his first
    eval.
  - Add `"other"` to the allowed list; lower `max_tokens` to about 500 for the batch.
- He said page 2 was read and recorded. The check question "which of the 4 key points did you
  miss?" was never answered.
- He tried to switch to DSA (Best Time to Buy and Sell Stock) instead of `categorise.py`. Named as
  a repeated pattern: Nov 10 (Build 1), Nov 21 (GET by id), Nov 25 (`categorise.py`). DSA feels
  comfortable because he is good at it now; the build is the gap interviewers probe.

### Nov 26: move to personal laptop

- From Nov 26 he studies on his personal laptop.
- All study work was pushed to his personal GitHub: the study repo (notes, STATE.md, the Claude
  scripts, page 2), the tracker site repo, and a new public CabDemo repo with the API code and
  `database/create_cabdemo.sql`. The script rebuilds the database (2 riders, 5 drivers, 2 rides,
  the CHECK rules and both filtered indexes). It was tested on a copy and needed
  `SET QUOTED_IDENTIFIER ON` because `sqlcmd` turns it off and filtered indexes need it.
- Found: he had deleted the `category` column from `statement.csv` so that Claude would not see
  it. That breaks `test_main.py` and removes the answers needed to score. Not committed; the clone
  has the original. Correct approach: keep the column, and send only the description to Claude in
  code.
- Setup on the new laptop (Git, Python, .NET 10 SDK, SQL LocalDB, the venv, the SDK, his own key
  in `.env`) is plumbing for the agent, capped at 30 minutes, not study time.

### Repeated patterns and stated preferences (Nov 9 to Nov 26)

- Late starts nearly every night (9:08, 9:27, 6:27, 11:27 PM, 12:49 PM, 10:02 PM, 6:59 PM).
- Reaching for LeetCode or new side ideas (voice agent, videos, AI dictionary) instead of the build.
- Skipping complexity on pasted solutions until he asked to be asked (Nov 24). After that he
  gave it unprompted once (Container With Most Water).
- Proof questions ("why is it allowed to drop this pointer?") come back half right: he knows the
  move but not the reason.
- Saying "done" or "perfect" before checking; the agent verifies files and runs code before logging.
- Strong side: two-pointer and hash-set patterns now come fast and clean (Two Sum II in 16 min,
  3Sum and Container solved himself).
- Preferences: he types logic and the setup of builds himself; the agent does plumbing (installs,
  paths, config). Hints before solutions until "show me". Wants the strict-teacher stance,
  orders not menus, short plain English with C# comparisons. Messages are voice-dictated.

### Open right now (as of Nov 26)

1. `categorise.py`: one batched call, JSON array, fence stripping, `json.loads`, compare with the
   real `category` column, print "N of 10 correct" (his first eval). Restore the CSV column first.
2. The 3-of-4-nights condition for the week of Nov 23: Thursday Nov 26 must be a full night, or
   Sunday Nov 29 switches to 2 must-dos.
3. Build 1 CRUD: `POST`, `PUT`, `DELETE` on `/api/riders`, Saturday Nov 28, 10:00 to 12:00. Also
   make `GetAllRiders` async with `ToListAsync`, inject the context through the constructor, and
   delete the leftover template files.
4. The categoriser pitch (2 minutes, 5-part shape, no invented numbers), and re-recording the
   document-request feature story with its measurement (eval set, precision, recall).
5. Page 2 library LLD: the written grill (5 questions) and the unanswered "which of the 4 points
   did you miss?".
6. Best Time to Buy and Sell Stock (moved to Thursday Nov 26, 5:10).
7. Unanswered quizzes: `FindAsync` vs `FirstOrDefaultAsync`; why `TestClient(app)` at module top
   is not run by pytest; say the 3Sum and Container reasoning out loud in 1 minute each.
8. The "20 to master first" AI terms quiz (promised after the Sunday review, not done yet).
9. Build 2 (`Books` API, alone) and `POST /rides/{id}/accept`, Saturday Dec 5.
10. "What to say" pages 3 to 8 (page 3, AI engineer core: RAG, agents, tool calling, evals, matters
    most). Small leftovers: Two Sum from memory, the C# library console app, SQL Level 2, Top K
    bucket sort, Valid Palindrome O(1) space.
11. Real numbers from his work AI features for the pitch (still blank).
