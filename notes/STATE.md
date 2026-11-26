# Study plan: current state and decisions

The handover file. A new agent reads this first, before it answers anything about the plan.
Update it at the end of every session (see the `study-plan-session` skill).

Last updated: Thu Nov 19, 2026, 8:30 PM. The calendar says Week 5. His work is still in Week 3
(about 2 weeks behind). Tonight: Longest Consecutive Sequence is done, and Build 1 `GET /api/riders`
reads CabDemo (200, 2 riders). Open tonight: the document-feature story out loud (9:20 block).

---

## Who and the goal

- Tarun: junior .NET developer (2 years; C#, EF Core, SQL Server, Azure) at a lending platform.
  He is moving into LLM application engineering. His work already has two AI features (an AI
  assessment of bank statements, and an AI transaction categoriser). He knows the work, but not
  the terms or the way interviewers ask about them.
- Goal: interview-ready by **Jan 11, 2027**, then apply (hard limit: end of Feb).
- Priorities he chose: the AI project, system design, DSA in Python, and "say it out loud".
  The DSA he has met in interviews is easy level (loops, hash maps), not graphs or trees.

## Where the plan lives (sources of truth, in order)

1. **This file**: where we are now, what is open, and why the plan looks like it does.
2. **The tracker site**: `C:\Learn stuff\ai-engineer-roadmap\data.js` (live at
   https://tarun-gudapati.github.io/ai-engineer-roadmap/). It has every week, night and Saturday
   task, the evening timetable and the rules. **This is the real plan.**
3. **Tonight's note**: the newest `notes\<weekday>_<month><day>.md` (for example `monday_nov2.md`).
   It turns one night of `data.js` into steps and hints.
4. `roadmap\roadmap.html` and the PDF are the **old, original plan**. They are out of date
   (they still list the loan tracker, the URL shortener and the news feed). Don't plan from them.

The ticks are saved in Tarun's browser (localStorage), so an agent can't see them. Ask him,
or use the "Done" list below.

## The evening shape (study nights Mon to Thu, 5:00 to 10:00)

5:00 start ritual, 5:10 Block 1 DSA (30 min), 5:50 Block 2 system design (70 min, split 35 + 35),
8:00 Block 3 AI project (75 min, he types every line), 9:20 Block 4 say it out loud (30 min),
9:50 shut down (tick the site, write 3 lines and tomorrow's first step), 10:00 hard stop.
Fri off. Sat 10:00 to 12:00: SQL or a mock, the cab app build, then catch-up. Sun: 45 min review.
Night tasks slide; they are not tied to a date.

## Week 2 (Oct 26 to Nov 1): what is done

- DSA: Two Sum, Contains Duplicate, Valid Anagram.
- System design: the Uber map (7 steps, boxes only); the double-booking race; the conditional
  `UPDATE ... WHERE ride_status = 1` with `@@ROWCOUNT`; the two-window lock test in SSMS;
  two unique filtered indexes.
- AI project: ran `/analyze`; read `main.py`; pushed `AI-eng-proj` to GitHub.
- SQL ladder Levels 0 and 1 (SQLBolt).
- Notes written: `system_design_questions.md` (31-question bank, small to big),
  `ai_interview_qa.md` (25 AI interview questions), and a model pitch for the AI assessment
  feature (in the chat, not a file).

## Open now (tonight's note `monday_nov2.md` covers the first four)

1. Done Nov 2: Group Anagrams (sorted-string key; he gave the complexity and why a list can't be a key).
2. Done Nov 2: the CabDemo `CHECK`. **Moved to tomorrow's Block 2:** the dirty-read demo
   (`READ UNCOMMITTED`, two windows), then questions 13 and 14 in `system_design_questions.md`.
3. `statement_api` (Nov 2): the 400s work. A CSV gives 200 (9 and 1), and a PNG or `.txt` gives 400.
   The column check names the missing columns. **Still open, first in the next Block 3:**
   change `except Exception as e` / `detail=str(e)` to `except UnicodeDecodeError` with a
   user-friendly message (he types it); write `test_main.py` with two `pytest` tests; push.
4. Talk (Nov 2): he said the AI assessment pitch once in his own words. Feedback: about 2 times
   too long; say Claude, RAG and prompt caching clearly; the result numbers are unclear
   (check "reduced by" versus "reduced to"); the dynamic-question UI must be described as
   structured output plus typed inputs; add a "what I'd do better" point; prepare "how did you
   measure accuracy". The RAG versus prompt-caching decision (84% cache hit rate) is the strong
   part. **Next:** re-record using the 5-part, 2-minute shape.
5. Still open from Week 2: re-solve Two Sum from memory; the library console app in C#
   (lists inside the service). Week 3 Night 4 needs it (move the lists into a repository).
6. Week 3 Night 1 tasks pushed back by tonight's catch-up: Top K Frequent; Anthropic SDK and
   the first hello call (key in `.env`); the categoriser pitch.
7. At work: the real numbers for the pitch's [brackets] (applications per week, assessor time
   per application, budget rows resolved automatically).

## CabDemo (LocalDB) right now

`(localdb)\MSSQLLocalDB`, database `CabDemo`, tables `Rider`, `Driver`, `Ride`.
`Ride`: `id, rider_id (NOT NULL, FK), pickup_location, drop_location, requested_time,
ride_status (CHECK 1 to 6), driver_id (NULL, FK)`.
Status codes: 1 Requested, 2 Accepted, 3 Ongoing, 4 Completed, 5 Cancelled, 6 Expired.
Indexes: `UX_Ride_Driver_Active` (driver_id where status in 2, 3) and `UX_Ride_Rider_Active`
(rider_id where status in 1, 2, 3).
CHECK `ck_ride_driver_status` (added Nov 2): status 1 needs no driver, 2 to 4 need a driver,
5 and 6 allow either. Ride 4 was fixed to status 1 with no driver. He skipped the three tests.
Read it with `sqlcmd -S "(localdb)\MSSQLLocalDB" -d CabDemo -Q "..."`.

## Decisions, and why (read this before you suggest a new plan)

- **Oct 29: map first, then zoom in.** He asked whether to start with the whole Uber design.
  Decision: draw the full map with boxes only, then go deep on one box each week. Week 7 redoes
  the full cab HLD with real depth. Reason: boxes without depth fail the follow-up questions,
  which is what happened in the Oct 24 interview's cab-booking paper round.
- **Nov 1: the cab system is one continuous build.** It started small (3 tables, SQL first in
  CabDemo), and it grows on Saturdays, weeks 3 to 7, in C#:
  W3 console app + EF Core + `RideService.AcceptAsync` with `ExecuteUpdateAsync` (rows affected
  == 1); W4 two tasks accept at once (only one wins), filtered indexes in `OnModelCreating`,
  idempotency key; W5 Redis for driver locations (`GEOADD`, `GEOSEARCH`); W6 ASP.NET minimal
  API (`POST /rides`, `POST /rides/{id}/accept`, `GET /rides/{id}`); W7 outbox + background
  worker, and Mock 2 presents the design using the running app.
  Reason: he wanted to code (EF Core, models, services) and not only draw boxes. A running app
  makes the diagrams defensible.
- **Separate design cases for variety:** LLD library app (W2 to W3), parking lot (W4), rate
  limiter (W8), notification system (W8), loan application system (W9), RAG pipeline (W9),
  LLM gateway (W10), agent design (W11), then mocks.
- **Nov 2: "continuous build or small systems that get bigger?"** The plan already does both:
  the cab app is the continuous build, and the cases above give variety. The gap he raised:
  after the cab app, the HLD cases are diagram and talk only, with no typed code. Offered: add a
  45-minute typed build to those cases (2 tables, 2 endpoints, 1 test). **Not decided yet.**
- **Nov 4: two speeds (he chose it).** He felt we were "hovering over a small bubble" (3 nights on
  the 400 fix, 20 minutes on venv and pip) while an interview could come any day. Decision:
  1. **Breadth first:** a one-page "what to say" sheet for every interview topic, in
     `notes/what_to_say/`. He reads it, says it out loud, then the agent grills him. Schedule
     (first half of Block 2, also in `data.js`): 1 LLD method + parking lot (W3N2, written),
     2 library LLD (W3N3), 3 AI engineer core (W3N4), 4 concurrency and data (W4N1),
     5 HLD method + building blocks (W4N2), 6 cab booking HLD (W4N3), 7 rate limiter +
     notifications (W4N4), 8 project and work stories (W5N1). Target: all 8 by about Nov 16.
  2. **Builds stay, but short:** he types the logic (queries, services, tests); the agent does
     the plumbing (venv, installs, config) without asking him to. Stuck 10 minutes: "show me".
  3. Folded into page 4: idempotency, retries. Dropped as separate nights: delivery guarantees.
  Reason: keywords get first rounds, but the follow-ups need the builds (Oct 24 lesson), and
  higher offers go to people with production numbers (evals).
  Still open: install `pytest` into the venv (agent does it) and he types `test_main.py`.
- **Nov 4 review he asked for: "am I inconsistent?"** Honest answer given: the main problem is
  re-planning mid-week (5 plan debates in 8 days: Oct 28, 29, Nov 1, 2, 4). Each one costs a
  session. Agreed rule: **plan changes only at the Sunday review**; during the week, write the
  question in "For Sunday" below and keep going. He wants to be a "jack of all trades"
  (about 70 to 80% DSA and design); agreed, with one deep thing (his work AI features and the
  project). External roadmaps are used as content inside this plan, not as a replacement
  (the DSA order already follows NeetCode's roadmap).
  He is scared of recursion, trees and harder DSA topics. Be gentle there: small steps, draw
  the call stack (pythontutor.com), watch the NeetCode video first, then solve.
- An existing `C:\Learn stuff\mini projects for LLD\CabBookingService` (ASP.NET, made Oct 24
  for interview prep) and `LoanTracer` (Sep) exist. Ask before you reuse them. The Saturday build
  is meant to be typed by Tarun.

- **Nov 4: the teacher deal (Drona and Arjuna).** He asked the agent to be the strictest,
  best teacher it can be: criticize him directly, give orders not options, and he follows.
  His side: start at 5:00, do the task given, send doubts to the Sunday list. Full stance is in
  `.cursor/rules/study-plan-context.mdc`. Every session ends with a verdict in "Session log".

## Decisions, Sunday review Nov 22 (all in `data.js`)

1. **Night size: keep the 4 blocks (he chose it).** Agent recommended 2 must-dos; he chose the
   full night. Condition agreed: if he finishes fewer than 3 of 4 nights in the week of Nov 23,
   the next Sunday switches to 2 must-dos with no new debate.
2. **Start time: keep 5:00 PM (he chose it).** Same condition as above.
3. **Applying: pause mass applying.** From Week 8, at most 3 roles a week that he would accept,
   and only after the pitch is recorded.
4. **Side quests:** Week 8's agent becomes a text agent for the course-selling firm (qualify a
   lead with tools; eval with 5 test leads). The voice agent waits until after the goal date.
   Content: only on Sunday, one short video of him explaining that week's topic. The friend's
   configurable app stays outside study hours.
5. **Goal date moves to Feb 1, 2027.** Weeks 3 to 12 moved 3 weeks later: Week 3 starts Mon
   Nov 23, and Week 12 ends Jan 31. The real switch is still March to June 2027 (brother's advice).
   W3 Saturday is now Build 1 CRUD; W4 Saturday is Build 2 (Books, alone) and `POST /rides/{id}/accept`.
Reason: he was 2 weeks behind the calendar, and the goal date had no buffer.
The old "For Sunday" list below is closed by these decisions.

## Build 1 status (Nov 19)

`C:\Learn stuff\CabDemo\CabDemo`, a controllers Web API on `net10.0`, runs at
`http://localhost:5078`. Done: `GET /api/riders` from the `Rider` table. Next: `GET /api/riders/{id}`,
`POST`, `PUT`, `DELETE`, then Build 2 (Books, alone), then `POST /rides/{id}/accept`.

## Decision Nov 8 (Sunday, so allowed): the C# build becomes two small CRUD APIs

He asked for a small API that connects to a database and makes changes, built twice: once with
help, once completely alone. This replaces the Week 3 Saturday cab console app.
1. **Build 1, with help:** an ASP.NET minimal API + EF Core on the existing CabDemo database,
   CRUD for `/riders` (GET all, GET by id, POST, PUT, DELETE). The agent creates the project
   and installs packages; he writes the entity, `DbContext` and endpoints.
2. **Build 2, alone, no hints:** a `Books` CRUD API for the library (his own tables, new
   project, new database). Review only after he says it's finished.
3. **Later, on Build 1:** `POST /rides/{id}/accept` with the conditional update (rows affected
   == 1). This is where it becomes the cab app; the Week 4 to 7 cab steps build on it.
To do at the Sunday review: update `data.js` (the W3 and W4 Saturday build items) to match.

## Session log (newest first; a verdict for every session)

- **Thu Nov 26, 2:38 PM: study moves to his personal laptop from now on.** The Anthropic key used
  so far is his own. Pushed `dbc6bc7` (first Claude call, `categorise.py` draft, page 2, notes).
  Not committed: he removed the `category` column from `statement_project/statement.csv` (the
  original is in `statement copy.csv`); `test_main.py` needs the column, so restore it and send
  only the description to Claude in code. CabDemo is now on GitHub:
  `github.com/Tarun-Gudapati/CabDemo` (public, `6e46532`), with `database/create_cabdemo.sql` that
  rebuilds the database (tested on a copy: 2 riders, 5 drivers, 2 rides, both CHECKs, both
  filtered indexes).
  Handover for the new laptop: `notes/chat_digest.md` (every study chat, Oct 13 to Nov 26, no
  work names), `notes/tracker/roadmap-progress-2026-11-26.json` (12 ticks; import on the site),
  six general skills in `.cursor/skills/`, and `.cursor/rules/answer-style.mdc` (plain English,
  TLDR). **A new agent on the personal laptop:** read this file, then the digest's last section.

- **Wed Nov 25 (W3N2), first message 6:59 PM: "whats for today".** Checked: no answers in
  `tuesday_nov24.md` (every `> ` line empty), `hello_claude.py` unchanged since Tue 4:35 PM (no
  `load_dotenv`, `max_tokens=100000`), no `categorise.py`, no Wed morning check-in. Unless he did
  it on paper, Tuesday after 5:05 PM was not done, so the Nov 22 condition (3 of 4 nights) is
  already at risk: Mon missed, Tue partial (DSA and half the Claude call). Order for tonight
  (7:00 to 9:50): finish `hello_claude.py`, page 2 read + 60 seconds, eat, `categorise.py`,
  written grill. Best Time to Buy and Sell Stock and the categoriser pitch move to Thursday.
  7:01 PM: he asked the agent to make the 3 fixes (accepted as plumbing; he wrote the call).
  `load_dotenv()` without override, because `.env` still has the placeholder; the call uses the
  system key. **First Claude call works (open since Nov 2):** reply as Tony Stark, input 40
  tokens, output 69. It said "Claude" but not the version: the real model is in
  `final_message.model`, not in the reply text. Next: page 2.
  8:28 PM: he says page 2 is done (read and the 60-second version). Asked for proof: which of
  the 4 points he missed. Next: `categorise.py` at 8:40, typed by him.
  8:30 PM: he asked for the DSA problem instead of the build; refused (third time: Nov 10, Nov 21).
  8:32 PM: he had already written `statement_api\categorise.py` (saved 8:27, typed by him).
  Agent ran it: all 10 categories correct by eye. Review: the code returns `None` for every row
  (compares the whole JSON reply with the category list); each reply is wrapped in a ```json
  fence, so `json.loads` would fail; 10 calls instead of one batched call; rows are changed and
  then lost (returns a closed `reader`); no count against the real column; `other` missing;
  `max_tokens=2000` for one word. Next: he fixes these and the code reports "10 of 10".

- **Mon Nov 23 (W3N1), first message at 10:02 PM: "what is a start ritual".** No study files
  changed today, and the Anthropic SDK is not in the venv. Night missed. Under the Nov 22
  condition he must now finish Tue, Wed and Thu (3 of 4), or the plan goes to 2 must-dos next
  Sunday. **Verdict:** wrong: the first night of the new plan, which he chose, started at zero.
  **First step, Tue Nov 24, 5:00:** the start ritual, then Monday's tasks (3Sum, page 2 library
  LLD, the first Claude call, the categoriser pitch).
  **Tue 12:33 AM: 3Sum correct** (sort, skip duplicate `i`, two pointers, skip duplicates after
  a match, break when `nums[i] > 0`). "A bit hard." Complexity not sent again (the third time):
  O(n^2) time; O(1) extra space besides the sort and the output. Asked whether he used a
  solution. Wrong: done after the 10:00 hard stop and against "sleep". Tuesday's 5:10 block
  becomes: explain 3Sum out loud in 1 minute, then Container With Most Water.
  12:34 AM: he asked that every pasted solution gets a follow-up question for its complexity,
  instead of the agent stating it. Added to `.cursor/rules/study-plan-context.mdc`.
- **Tue Nov 24 (W3N2), 3:38 PM: Container With Most Water, correct.** Brute force O(n^2) and
  O(1), then two pointers O(n) and O(1). **He gave both complexities without being asked**
  (first time). Asked: why moving the shorter side cannot lose the best answer.
  Clean-up: no parentheses around `while` conditions.
  3:42 PM, why move the shorter side: "we need the bigger end" (half right; no reason given).
  Taught: the shorter side caps the height, and moving the taller side only shrinks the width,
  so every other pair with the shorter side is smaller. He says it again at 5:10.
  3:48 PM: page 2 written by the agent (`notes/what_to_say/02_lld_library.md`): Book versus
  BookCopy, one `Member` + `MemberType` + `IBorrowPolicy`, `IFinePolicy`, Observer for
  reservations, the last-copy race as a conditional update. Next: he reads it, says the
  60-second version, then the grill (5 questions).
  3:53 PM: he swapped the order (the Claude call first, page 2 after). He doesn't remember
  the Nov 6 library work; page 2 starts from zero. Agent setup: `anthropic` 2.13.0 and
  `python-dotenv` in `statement_api\.venv`; `statement_api\.env` with a placeholder key
  (git-ignored, checked). A system `ANTHROPIC_API_KEY` already exists. Model for the hello
  call: `claude-haiku-5-5` (docs checked Nov 24). He writes `hello_claude.py`.
  4:03 PM first try: 4 bugs (model with a dot, `max_tokens` inside the message, `message`
  not `content`, `content[0]` may be thinking) plus no `load_dotenv`, no usage. 4:35 PM second
  try: fixed 3, switched to `messages.stream` on his own (because `max_tokens=100000` made the
  SDK refuse a normal call; he explained it right). Still open: `load_dotenv`, `max_tokens`
  500, `get_final_message()` inside `with`, paste the output. Quiz "why more input tokens than
  words": "a token is four letters" (half; taught: words split, plus message formatting tokens).
  5:05 PM: he asked for the rest of tonight as a file, to work alone and report back on Wed
  morning. Written: `notes/tuesday_nov24.md` (say the DSA answers, page 2 read + self-grill
  with answer blanks, finish `hello_claude.py` + `categorise.py` to JSON, categoriser pitch,
  what to tick). **Wed morning first step: review his answers in `tuesday_nov24.md`.**
  3:41 PM: he wrote 3Sum himself, brute force and optimal. Complexity right: O(n^3), then
  O(n^2), O(1) space. Added: Python's `sorted` makes a new list (O(n)), and the output is extra.

- **Sun Nov 22, started 12:49 PM (planned 9:30 AM).** `RidersController.cs` unchanged since
  Thu 8:06 PM, so `GET /api/riders/{id}` was not done. Order: write it now (12:50 to 1:15),
  then the Sunday review (1:20 to 2:05).
  **1:06 PM: `GET /api/riders/{id}` done** (`async`, `FindAsync`, 404 when null). Checked by
  the agent: `/api/riders/1` gives 200 with Tarun, `/api/riders/99` gives 404. He said he
  "woke up early and finished"; the file was saved at 1:06 PM and was unchanged at 12:49.
  Review: `GetAllRiders` is still sync; the `DbContext` is still injected per method.

- **Sat Nov 21, 11:28 PM (asked for "all the AI buzzwords").** One minute after the order to do
  `GET /api/riders/{id}`. The agent wrote `notes/ai_dictionary.md` (about 200 terms in 12 groups,
  ★ = interview-core, plus "the 20 to master first"). It is reference for Block 4 and the
  Sunday review, not tonight's task. Order stands: the endpoint, stop at 11:55.

- **Sat Nov 21, 11:27 PM (asked "now what").** The 10:00 AM Saturday slot was missed. No study
  files changed since Thu 8:30 PM. The Thursday 9:20 story is not logged. Order given: the
  minimum day only, `GET /api/riders/{id}` with `FindAsync` and `NotFound`, stop at 11:55,
  sleep. Sunday Nov 22, 10:00 AM: the 45-minute review (overdue since Nov 8).
  11:30 PM: he moved `GET /api/riders/{id}` to Sunday 9:30 AM and asked for LeetCode. Allowed,
  because the minimum day rule names Block 1. Given: **Two Sum II** (W3N4, not done yet), 25
  minutes, stop at 11:55.
  **11:46 PM: Two Sum II correct and optimal in 16 minutes** (two pointers from both ends,
  1-based return). He did not send the complexity, which was asked: O(n) time, O(1) space.
  Clean-ups: the last `elif` should be `else`; no parentheses around conditions; the problem
  guarantees one answer, so `[-1, -1]` is not needed. Why moving a pointer is safe: he said
  "the stop value could be larger than the sum" (half right; `[2, 3, 4]`, target 5 breaks it).
  Taught: even with the smallest partner the sum is too big, so that number is in no pair.
  **Verdict:** good: clean, fast, and right on the first try. Wrong: the Saturday slot was missed,
  `GET /api/riders/{id}` moved for the third time, and the complexity line was skipped again
  (Nov 9 too). **First step, Sun Nov 22, 9:30 AM:** `GET /api/riders/{id}`, then the 10:00 review.

- **Thu Nov 19, 5:00 to 8:30 PM (logged at 8:30).** At 4:14 PM he pitched side quests: Claude
  video with Remotion, content creation, a configurable app he is designing with a friend, and
  interviews he conducts. All went to "For Sunday". Then he worked.
  **Longest Consecutive Sequence (5:39):** brute force first (a hand-written O(n^2) swap sort,
  then a scan; an empty list wrongly returns 1). Then the set version in half the time:
  correct, starts a count only when `n - 1` is not in the set, O(n) time and O(n) space.
  Clean-up: start at 0 and drop `return min(longestConsec, len(nums))`.
  **Build 1 (he typed it):** deleted the joke controller (6:25); added
  `Microsoft.EntityFrameworkCore.SqlServer` 10.0.15 (6:56); `Models/CabDbContext.cs` with
  `DbSet<Rider> Riders`; `Models/Rider.cs` with `[Table("Rider")]` (he beat the table-name
  trap); `AddDbContext` + `UseSqlServer` from `DefaultConnection` in `Program.cs`;
  `RidersController` `GET /api/riders`. Checked by the agent at 8:30: 200 and
  `[{"id":1,"name":"Tarun",...},{"id":2,"name":"Joe","email":null,...}]` from LocalDB.
  Review for next time: use `async` and `ToListAsync`; inject the `DbContext` in the
  constructor instead of `[FromServices]`; delete `WeatherForecast.cs`; remove the leftover
  `CabDemoController` in `ValuesController.cs` (still hardcoded strings).
  **Verdict:** good: Build 1, open since Nov 8, finally reads the database, typed by him; he
  found the set trick on his own. Wrong: four side quests pitched before the work; Mon Nov 16
  to Wed Nov 18 gave no study work (Nov 12 to 15 were for his friend, which is life); the
  build started 37 minutes late (6:27, not 5:50). **Next first step:** the document-feature
  story out loud tonight at 9:20; then Sat Nov 21, 10:00: `GET /api/riders/{id}` and `POST`.

- **Wed Nov 11, 7:30 to 8:45 AM (job applications, not a study session).** Naukri profile set
  to AI engineer (no numbers). Applied via Naukri's own Apply to 5: Infosys Generative AI
  Engineer, Infosys Gen AI LLM Engineer, Quantzig GEN AI Engineer, Infosys AI/ML Engineer
  (GenAI, ML, AWS), Infosys Gen AI Developer. Synergy (AI Engineer, Hyderabad) half-filled.
  He asked the agent to enter 2.5 years of agentic AI experience on forms and the resume; the
  agent refused (his AI work started late 2025; total 2.5 years is used where asked). Then he
  asked "what do I lack". Answer given: evals and numbers, a RAG pipeline he built himself, an
  agent with tool calls in code, Python fluency, design depth, and above all finishing.
  **Verdict:** good: he asked the right question at the end. Wrong: pushing to fake experience
  instead of building it. **Tonight, first:** Build 1 (EF package, `Rider`, `DbContext`,
  `GET /riders`), then the pitch numbers from work.

- **Tue Nov 10, from 9:27 PM** (stayed late at work building AI features: the agent now asks
  for documents when a question needs them, and he is adding an AI chatbot to the legacy
  assessor app). He asked for a pass. Answer: a partial pass. The work is his "one deep thing"
  and real interview material, but only if he turns it into stories, and it doesn't replace
  the plan. Build 1 so far: `C:\Learn stuff\CabDemo\CabDemo` was created as a controllers Web
  API (not a minimal API; accepted), with two test controllers that return hardcoded strings.
  No EF Core package, entity or `DbContext` yet. The joke controller must be deleted before
  any commit.
  **Next session starts with:** the Sunday review, then the EF package, `Rider` entity,
  `DbContext`, connection string and `GET /riders` from the database. Also, 3 lines each on
  the two new work features (what, why, how measured).
  At 9:57 he asked for a LeetCode problem instead; refused (3 minutes left, EF package and
  entity not started). DSA next: **Longest Consecutive Sequence** (hint given: set lookups).
  10:07 PM: he gave the 3-line story for the document feature. What and why: good and concrete
  (the "I've repaid it" example, which needs a closure letter or statement; before, the agent
  only left a note for the assessor). How measured: vague at first. Taught: an eval set from
  past cases, precision and recall, and fewer assessor follow-ups as the production metric.
  **Verdict:** good: he stayed late on real AI work, and the story came out well once framed.
  Wrong: a second start after 9 PM, the 9:47 tasks were skipped, and he reached for LeetCode
  instead. **Tomorrow, first:** the Sunday review, then Build 1 (EF package, `Rider`,
  `DbContext`, `GET /riders`), Longest Consecutive Sequence, and say the feature story out loud.

- **Mon Nov 9, from 9:08 PM** (busy earlier with remote systems, local models and guardrails).
  The agent set up the Build 1 project; **he asked not to have it built for him**, so it was
  deleted. **He builds Build 1 himself, setup included, on Tue Nov 10, as the whole focus of the
  session** (`dotnet new web`, EF Core SqlServer package, connection string, entity, DbContext,
  endpoints). Hints only. The `Rider` table trap: `DbSet` named `Riders` looks for a `Riders`
  table. Tonight: a LeetCode problem instead.
  **Product of Array Except Self (medium): correct and optimal**, prefix pass then suffix pass
  in the same output list (the bonus). Sent at 12:31 AM (he fell asleep first). Clean-ups: the
  `answer[0] = 1;` line isn't needed, and no semicolons. He didn't state the complexity:
  O(n) time, O(1) extra space.

- **Sun Nov 8 (Diwali), 4:09 to 4:29 PM.** **Dirty-read demo done** (open since Nov 2): he saw
  `READ UNCOMMITTED` read 'FAKE', rolled back, and ride 2 is back to '123 Main St' with no open
  transaction (checked). Learned: what a transaction, `COMMIT` and `ROLLBACK` are (compared with
  git commit and EF `SaveChanges`); atomicity; the isolation levels table; `NOLOCK` equals
  `READ UNCOMMITTED`. He first thought the demo was already done (it wasn't); he then did it
  straight away. Bonus not done: the same test with `READ COMMITTED`.
  The Sunday review was not done (Diwali); do it at the start of the next session.
  **Next session (Mon Nov 9) starts with: Build 1** (see the Nov 8 decision). Then the Sunday
  review list.

- **Sat Nov 7, from 1:02 PM (the 10:00 slot was missed).** Learned space complexity (extra
  memory; hidden copies; the recursion stack; the time versus space trade). Contains Duplicate
  space O(n): right. **`test_main.py` finished: 2 passed**, and the upload feature is done
  (open since Oct 29). Pushed to `AI-eng-proj`: `c78b00e` (feature + tests) and `253af23`
  (notes, `.cursor` rule and skill). The work account's username was removed from public files.
  Next: the dirty-read demo, SQL Level 2, the cab app build in C# (Saturday task).

- **Fri Nov 6 (rest day, his choice), 7:46 to 8:27 PM, for fun: library LLD, first steps.**
  Requirements given (college library; book and copies; students 3 books for 14 days, teachers
  5 for 30; fine of Rs 10 a day; reserve and notify; librarian adds books). He listed the nouns
  and verbs well (missed search and pay). Learned: verbs that leave a record become classes
  (borrow creates `Loan`, like `Ticket` and `Ride`); name records after the event. His `Loan`:
  MemberId, dates, no title or author (normalization, his own idea). Fixed: `CopyId`, not
  `BookId`. He asked whether to store `DueDate`; answer: yes, as a snapshot, because rules
  change and overdue queries stay simple.
  Then Valid Palindrome: correct (regex clean, then two pointers), O(n) time and O(n) space.
  Open: the O(1)-space version (skip with `isalnum()` on the original). Clean-ups: no
  semicolons, the empty-string check isn't needed.
  **Open for page 2:** student versus teacher (enum and rules, or subclasses), the other
  classes and relationships, patterns (Observer for reservation notices, Strategy for fines),
  and the concurrency case (two members reserve the last copy).

- **Thu Nov 5 (W3N3), started 2:06 PM.** Parking lot grill finished, about 7.5/10 overall:
  Q2 classes 7 (retry, from 4), Q3 concurrency 8 (retry, from 5), Q4 patterns 6, Q5 EV
  extension 8 (after his follow-up). He learned: nouns to classes, details to fields, verbs to
  methods; enum when only data differs, interface when behaviour differs; Strategy, Factory,
  Observer; Singleton pattern versus DI lifetime (scoped is fine when state is in the DB);
  config for prices; additive migrations. Repeated gaps: tells a story instead of naming
  classes; reaches for Kafka where a conditional update is enough; forgets to say what doesn't
  change. He said "I don't know" honestly, which is good.
  Then Top K Frequent: correct (count dict, sort pairs by count, take k), O(n log n) after a
  correction (he first said O(n)). Review points: use `get` not `setdefault`, don't reuse `freq`
  for the sorted pairs, use a list comprehension. Bucket-sort O(n) version still open.
  Stopped at 4:42 PM for the gym and lunch (about 2.5 hours, a full night under the smaller plan).
  Verdict: good session; he stayed with hard questions and improved on every retry.
  Slip: `test_main.py` skipped again; it has been put off since Oct 29.
  **Next session starts with:** `test_main.py` + push (first, 15 minutes, no skipping), then the
  dirty-read demo. Fri Nov 6 is off; next is Sat Nov 7, 10:00 (SQL Level 2, cab app build).

- **Wed Nov 4 (W3N2), studied at the office after a full work day, stopped at 7:17 PM.**
  Done: the `except` fix; read page 1 (parking lot); grill Q1 (clarifying questions) 7/10, Q2
  (classes) 4/10 (missed `ParkingSpot`, scoped out the monthly pass the interviewer gave, no
  relationship words). Slip: the first hour went on three plan debates. Not a slip: the 5:19
  start (he was still at work). He apologized; no need. He loved learning from a page and then
  being grilled.
  **Next session starts with:** the Q2 retry (structure, what moves through, money), then grill
  Q3 to Q5 (concurrency, patterns, extensions), 10 minutes. Then Top K Frequent, `test_main.py`
  + push, the dirty-read demo, the pitch re-record, the first Claude call (pick 2 if short on time).

## For Sunday (Nov 8) review

- **Job timing (his brother's advice, Nov 10):** take the hike (Dec or Jan), stay about 3 months
  after it, and switch around March to June 2027. Agent's view: sound. The hike raises the base
  that new offers are calculated from. Keep "interview-ready by Jan 11", use Jan and Feb
  interviews as warm-ups, and make the real switch from March to June. This removes the
  deadline pressure, which supports the smaller nightly plan.
- **Target 25 to 26 LPA:** possible at GCCs and product companies for GenAI roles at about 3
  years' experience (one Bengaluru source: GCC 22 to 38 LPA, product 30 to 52 LPA, indicative).
  **Not at the Big 4 consulting firms**: Deloitte and PwC AI engineer medians are about 13 to 17
  LPA (Levels.fyi). How far he can jump also depends on his current CTC (not known).
- Resume v1 now (not Week 11), so he can start applying earlier.
- **Wed Nov 11, 7:37 AM: he chose to apply now** to every relevant AI engineer role in Pune,
  Bangalore and Hyderabad. This goes against the Nov 10 timing (switch Mar to Jun 2027). He was
  warned about failed interviews and the 6-month cooldown. He also wants LangChain and LangGraph
  on Naukri now ("will learn"). The agent refused to type them (not used yet) and offered to add
  them after one small LangGraph build. Decide on Sunday: keep applying or pause.
- A gentle recursion ramp before trees: sum a list, reverse a string, factorial, then max depth.
- Check the two-speed plan after one week: is the pace right?
- **The plan is too big for his real evenings** (agreed Nov 4). He has never finished a planned
  night, and real evenings give about 2 to 2.5 hours. Proposal: 2 must-dos per night (one 60-minute
  main block rotating design and build, plus 30 minutes of DSA; talk practice is 10 minutes inside
  them). "Done" means the 2 must-dos. Measure real hours for a week; move the goal date 2 to 3
  weeks if needed.
- His preferred way to learn: a "what to say" page, then build it, then get grilled on it.
- **Late work evenings (Nov 9 and 10, both started after 9 PM).** He stays late at work
  building AI features. Decide whether the plan starts at 5:00 or moves to a fixed later slot
  (for example 8:30 to 10:30), and whether work AI features count toward Block 3 on those
  nights (only if he writes them up as stories).
- **Mon Nov 16: a voice agent for a friend's course-selling calls.** He wants to research it
  and build it, so the friend's sales calls cost less. He missed Thu Nov 12 through Sun Nov 15
  because a friend's mother died. That absence is life. The new project on Monday night is a
  plan change. Agent's view: do not change the plan this week. Tool calling is Week 7. The
  agent loop is Week 8. Build 1 is still open (no EF Core, and the joke controller is still in
  `ValuesController.cs`). A phone bot is the hard form of an agent. Sunday Nov 22 can decide
  whether a text agent for that firm replaces the Week 8 agent. Tonight stays Build 1.
- **Thu Nov 19: content creation, a friend's configurable app, and conducting interviews.**
  He calls these side quests beside the main quest. At 10:38 AM he researched Claude video
  skills (Remotion). He is also designing a configurable system with a friend, and he has been
  in interviews as an interviewer. Agent's view: do not change the plan. From the Mon Nov 16
  order until Thu Nov 19, CabDemo still has no `DbContext`. Content counts only when the video
  is him answering a plan topic. Interview questions count only when he writes them and says
  the answers. The friend's system waits for Sunday Nov 22. Tonight stays Build 1.

## Repos, paths and accounts

- `c:\Learn stuff\python` = `github.com/Tarun-Gudapati/AI-eng-proj` (public). It has `Exercises\`
  (Python Levels 1 to 5), `statement_project\` (`analyze.py`, `statement.csv`: 9 loaded, 1
  skipped), `statement_api\` (FastAPI: `main.py`, `analysis.py`), `notes\`, `ai_term_map.md`.
- `C:\Learn stuff\ai-engineer-roadmap` = `github.com/Tarun-Gudapati/ai-engineer-roadmap` (the site).
- `C:\Learn stuff\CabDemo` = `github.com/Tarun-Gudapati/CabDemo` (Build 1; rebuild the database
  with `sqlcmd -S "(localdb)\MSSQLLocalDB" -i database\create_cabdemo.sql`).
- From Nov 26, study happens on his personal laptop.
- Both repos use the **personal Tarun-Gudapati** account. Their local git config already sets the
  author. The work GitHub account is for the company repos only.
- Python: Command Prompt, `statement_api\.venv\Scripts\activate.bat`, then `uvicorn main:app --reload`.
- **Public repos: keep the company name, internal project names and colleagues out of every
  committed file.** Say "work" or "a lending platform".
