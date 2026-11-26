# Tuesday Nov 24 (Week 3, Night 1): the first Claude call, then the library LLD

Tonight finishes the Claude hello call (open since Nov 2), then page 2 and the categoriser
pitch. You work alone tonight. Write your answers in the `> ...` lines in this file. Tomorrow
morning, tell the agent "check tuesday_nov24.md", and it reviews everything here.

Already done today: 3Sum (written alone, both versions), Container With Most Water (both
versions, with the complexity you gave without being asked), the SDK install and `.env`.

---

## 5:00 to 5:10: start ritual

Read this file to the end once. Then 5 flashcards from `ai_term_map.md`: say each term in one
sentence, out loud.

---

## Block 1 (5:10 to 5:40): say the two DSA answers out loud

Today's two problems are done. This block is for saying them out loud, because interviews grade
the explanation, not only the code.

1. **3Sum, 1 minute, out loud, timer on.** The idea, why you sort first, how you skip
   duplicates, then the time and space complexity and why. Then write one line:
   > 3Sum in one line:
2. **Container With Most Water, 1 minute.** Why do you move the shorter side? Say the three
   steps (what sets the height, what moving the taller side does, so what).
   > Why move the shorter side:
3. **Two Sum II, 30 seconds.** Why moving a pointer cannot skip the answer.
   > Why it is safe:

If you finish early, re-solve Two Sum from memory in 10 minutes (open since Week 2).
> Two Sum from memory: done / not done, time taken:

---

## Block 2 (5:50 to 7:05): page 2, the library LLD

Open `notes/what_to_say/02_lld_library.md`.

### Part 1 (35 min): read, then say it

1. Read the page once, slowly. You don't need to remember Nov 6. The page starts from zero.
2. Close it. Say the 60-second version out loud without looking. Record it on your phone.
3. Listen once. Did you say these 4 things: Book versus BookCopy, `Loan` with a stored due date,
   one `Member` with a type plus policies, the last-copy race?
   > Which of the 4 did you miss:

### Part 2 (35 min): grill yourself (page closed, under 1 minute each)

Write each answer in 2 or 3 lines, from memory. Open the page only after all 5 are written.
Then mark each one: right, half, or wrong.

1. Why split `Book` and `BookCopy`? What breaks if you don't?
   > 
2. Student and teacher: enum or subclasses? When would you switch to subclasses?
   > 
3. Two members want the last copy at the same moment. What happens in your design? Name the
   SQL shape.
   > 
4. Why store `DueOn` on the `Loan` instead of working it out from the borrow date?
   > 
5. Add renewals. Which classes change, and which don't?
   > 

> Self-score out of 5:

---

## 7:05 to 8:00: cook and eat. No screens.

---

## Block 3 (8:00 to 9:15): finish the Claude call, then the first real prompt

### Part 1 (20 min): finish `statement_api\hello_claude.py`

Three fixes from this afternoon's review:
1. `from dotenv import load_dotenv`, then `load_dotenv(override=True)` at the top, before the client.
2. `max_tokens=500`.
3. Move `stream.get_final_message()` inside the `with` block.
4. Label the prints: `print("input tokens:", ...)`.

Run it:
```
cd "c:\Learn stuff\python\statement_api"
.venv\Scripts\activate.bat
python hello_claude.py
```
Paste what it printed (the reply and both token counts):
> 

Question: in your C# work, which class or method does the same job as `client.messages.create`?
> 

### Part 2 (50 min): Claude categorises the transactions and returns JSON

This is the next build in `data.js` (Week 3, Night 2). New file: `statement_api\categorise.py`.

The goal: send the descriptions from `statement_project\statement.csv` to Claude, and get back
JSON that you can load with `json.loads`.

Steps (hints, not answers):
1. Read the CSV with `csv.DictReader`. Collect each row's `date`, `description` and `amount`.
   Leave out the `category` column: that is the answer you want Claude to find.
2. Pick a fixed list of allowed categories: `income`, `housing`, `groceries`, `transport`,
   `fees`, `gambling`, `other`. Say why a fixed list matters (hint: you can't count or test
   free text).
3. Write the prompt. Tell Claude: the allowed categories, "return only JSON", and the exact
   shape you want, for example a list of objects with `description` and `category`.
   Put the transactions in the prompt as JSON (`json.dumps`).
4. Use `client.messages.create` (not stream), `max_tokens=1000`.
5. Take the text block, then `json.loads` it. Print each description with its category.
6. Compare with the real `category` column. How many did Claude get right out of 10?
   > Claude got ___ of 10 right. The wrong ones:

What breaks (think, then write one line): what happens to `json.loads` if Claude adds
"Here is your JSON:" before the JSON? That is tomorrow's build (a Pydantic model and handling
broken JSON).
> What breaks:

Stuck for 10 minutes on any step: write down exactly where, and move on. The agent reviews it
in the morning.

---

## Block 4 (9:20 to 9:50): the categoriser pitch, 2 minutes

The work AI transaction categoriser. Use the 5-part shape. Keep it to 2 minutes.

1. **Problem:** what took the assessor time before? (one sentence)
   > 
2. **What you built:** what goes in, what the model does, what comes out. Say "Claude".
   > 
3. **One hard decision:** why do code rules override the model for some transactions?
   > 
4. **Result:** a number, or say "I'm measuring it with an eval: AI category versus what the
   assessor kept". Don't invent a number.
   > 
5. **What I'd do better:** one honest point (for example an eval set, or precision per category).
   > 

Then say it out loud with a timer, record it, listen once, re-record once.
> Final length (minutes:seconds):

---

## At work tomorrow (office hours, not study time)

Find one real number for the categoriser: how many transactions it categorises per week, or how
often assessors change its category.
> The number:

---

## 9:50: shut down

Tick the site (tracker, these are all done or done tonight):
- **Week 3, Night 1:** DSA (Top K, done Nov 5), System design (CHECK + isolation levels, done
  Nov 2 and Nov 8), AI project (hello call, if Part 1 ran), Say it out loud (categoriser pitch,
  if recorded).
- **Week 3, Night 2:** DSA (Product of Array, done Nov 9), System design (page 1, done Nov 4 and
  5), AI project (categorise to JSON, only if Part 2 ran).
- **Week 3, Night 3:** DSA (Valid Palindrome, done Nov 6). System design (page 2), only if the
  grill is written.
- **Week 3, Night 4:** DSA (Two Sum II, done Nov 21).
- **Week 4, Nights 1 and 2:** DSA (3Sum and Container With Most Water, done today).

Write 3 lines here, then stop at 10:00, even in the middle of a block.
> 1.
> 2.
> 3.
> Tomorrow's first step:
