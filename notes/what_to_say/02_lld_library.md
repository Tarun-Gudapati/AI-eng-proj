%88# What to say 2: a library management system (LLD)

Goal: if an interviewer says "design a library system", you can run the 7-step method from
page 1 for 30 minutes and sketch the classes. You started this on Nov 6 (nouns, verbs, `Loan`).
This page finishes it. Read it once, then say each section out loud without looking.

---

## Step 1: questions to ask

- Who uses it? Members only, or librarians too? (Usually both.)
- One kind of member, or several? (A college: students and teachers, with different limits.)
- Does the library hold several copies of one book? (Yes. This is the key question.)
- Limits: how many books at once, and for how many days?
- Fines: how much per day late? Is there a maximum?
- Can a member reserve a book when every copy is out? Who gets told when it comes back?
- Search by what? Title, author, subject, ISBN?

Then say your scope: "A college library. Students borrow 3 books for 14 days, teachers 5 for
30 days. The fine is Rs 10 a day. Members can search, borrow, return, reserve, and pay fines.
Librarians add books and copies. Out of scope: e-books, inter-library loans, a payment gateway."

## Step 2: entities

`Library`, `Book`, `BookCopy`, `Member` (with `MemberType`), `Librarian`, `Loan`, `Reservation`,
`Fine`, `BorrowPolicy`, `FinePolicy`, `CatalogSearch`, `NotificationService`.

The rule you learned on Nov 6: **a verb that leaves a record becomes a class.** Borrow leaves
a `Loan`. Reserve leaves a `Reservation`. Paying a fine changes a `Fine`. Name the record after
the event, like `Ticket` in the parking lot and `Ride` in CabDemo.

## Step 3: relationships

- A `Book` **has** many `BookCopy`s. The book is the title (ISBN, title, author). The copy is
  the physical item on the shelf (barcode, status). **This split is the point most candidates
  miss.** You borrow a copy, not a book.
- A `Loan` **references** one `BookCopy` and one `Member`, with the borrow date, the due date
  and the return date. Use `CopyId`, not `BookId` (your Nov 6 fix).
- A `Reservation` **references** a `Book` (any copy will do) and a `Member`, with a queue position.
- A `Fine` **belongs to** one `Loan`.
- A `Member` **has** many `Loan`s and `Reservation`s over time.

**Student versus teacher (the open question from Nov 6).** Only the *rules* differ: the book
limit and the number of days. The behaviour (borrow, return, reserve) is the same. So use one
`Member` class with a `MemberType` enum, and put the rules in a `BorrowPolicy`. This is the same
call as vehicles on page 1: subclasses only when the types *behave* differently.

## Step 4: the classes (C#, signatures only)

```csharp
enum MemberType { Student, Teacher }
enum CopyStatus { Available, OnLoan, Reserved, Lost }
enum LoanStatus { Active, Returned, Overdue }

class Book     { string Isbn; string Title; string Author; string Subject; List<BookCopy> Copies; }
class BookCopy { string Barcode; Book Book; CopyStatus Status; }
class Member   { int Id; string Name; MemberType Type; }

class Loan {
    int Id; BookCopy Copy; Member Member;
    DateTime BorrowedOn; DateTime DueOn; DateTime? ReturnedOn; LoanStatus Status;
}

class Reservation { int Id; Book Book; Member Member; DateTime CreatedOn; bool Notified; }
class Fine        { Loan Loan; decimal Amount; bool Paid; }

interface IBorrowPolicy { int MaxBooks(MemberType t); int LoanDays(MemberType t); }
interface IFinePolicy   { decimal FineFor(Loan loan, DateTime returnedOn); }
class PerDayFine : IFinePolicy { /* Rs 10 for each day after DueOn, optional cap */ }

interface INotifier { void Notify(Member m, string message); }   // Email, SMS

class LibraryService {
    Loan Borrow(Member m, string barcode);         // check the limit, the copy is free, set DueOn
    Fine? Return(string barcode);                  // close the loan, work out the fine, serve the queue
    Reservation Reserve(Member m, string isbn);    // only when no copy is free
    IEnumerable<Book> Search(string text);
}
```

**Why store `DueOn` on the `Loan`?** (You asked on Nov 6.) It is a snapshot. If the rule changes
from 14 to 21 days next term, old loans keep their real due date. The "overdue" query also
stays simple: `WHERE ReturnedOn IS NULL AND DueOn < today`.

The flows to say out loud:
- **Borrow:** count the member's active loans against `MaxBooks`, check the copy is Available,
  create a `Loan` with `DueOn = today + LoanDays`, mark the copy OnLoan.
- **Return:** set `ReturnedOn`, work out the fine with `IFinePolicy`, mark the copy Available.
  If someone has reserved the book, mark the copy Reserved and notify the first person in the queue.

## Step 5: patterns and SOLID (say where, and why)

| Pattern | Where | Why |
|---|---|---|
| **Strategy** | `IBorrowPolicy`, `IFinePolicy` | A new fine rule (a cap, a grace day) is a new class; `LibraryService` doesn't change |
| **Observer** | a returned book notifies the people waiting | The return code doesn't need to know about email or SMS |
| **Repository** | `ILoanRepository`, `IBookRepository` | Tests use in-memory lists; production uses EF Core (like your library console app) |
| **State** (optional) | `CopyStatus`, `LoanStatus` | Only legal moves: Available to OnLoan, never Lost to OnLoan |

SOLID, one line each:
- **S**: `LibraryService` coordinates; fines live in `PerDayFine`, notices in `INotifier`.
- **O**: a teacher rule change is data or a new policy, not an `if` added to `Borrow`.
- **D**: `LibraryService` depends on the interfaces, injected through the constructor.

## Step 6: concurrency and edge cases

- **Two members borrow the last copy at the same moment.** It is check-then-act again, the same
  race as two drivers and one ride, and two cars and one spot. The fix is the same: one atomic
  step. `UPDATE BookCopy SET Status = 'OnLoan' WHERE Barcode = @b AND Status = 'Available'`,
  then check rows affected == 1. If it is 0, someone else won: say "no copy available".
- **Two members reserve when one copy comes back.** The queue decides: the oldest
  `Reservation` wins. Hold the copy for a fixed time (for example 2 days). If they don't collect
  it, the next person in the queue gets it.
- **Member at the limit:** `Borrow` refuses before it touches any copy.
- **Unpaid fines:** a rule such as "no new loans while a fine is unpaid". Say it as a policy.
- **Lost copy:** the status becomes Lost, and a fine equals the book's price.

## Step 7: extensions they ask about

- **E-books:** a copy with no physical limit, or a licence count. A new `CopyType` and a policy.
- **Several branches:** a `Branch` on each `BookCopy`; search shows where copies are.
- **Renewals:** extend `DueOn` once, only if nobody has reserved the book.
- **Scale to a city:** now it is HLD: a service, a database, search with an index, notices on a queue.

---

## The 60-second version (say this first, then go deeper when asked)

"I'd clarify who uses it, the member types and their limits, whether there are several copies
of a book, and the fine rules. The key split is Book versus BookCopy: a book is the title, a copy
is the physical item, and members borrow copies. Borrowing creates a Loan that links a copy and a
member, with a due date stored as a snapshot. Students and teachers differ only in their limits,
so I'd use one Member with a type and put the limits in a borrow policy, and the fine in a fine
policy, both as Strategy. Returning a book notifies the first reservation in the queue, which is
Observer. The tricky part is concurrency: two members can grab the last copy, so borrowing is one
conditional update that checks rows affected."

## Terms to say naturally

Book versus BookCopy, snapshot, Strategy, Observer, Repository, enum versus subclass, state
transitions, check-then-act, atomic update, rows affected, queue, extensibility.

## Grill yourself (answer out loud, under 1 minute each)

1. Why split `Book` and `BookCopy`? What breaks if you don't?
2. Student and teacher: enum or subclasses? When would you switch?
3. Two members, the last copy, the same moment: what happens in your design?
4. Why store `DueOn` instead of working it out from the borrow date?
5. Add renewals: which classes change, and which don't?
