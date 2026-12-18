# CPSC 310 — Final review (Fri Dec 18, 12:00)

## Exam at a glance

- The final is on Fri Dec 18 from 12:00 to 14:30 in OSB1. Bring your UBC ID.
- It is worth 40% of the course grade.
- It is cumulative. Any lecture from the first to the last can appear.
- It is closed book and on paper. No devices are allowed.
- The instructor said it is longer than the midterm, with more code to read and write and with open-ended design questions.
- You may bring one cheat sheet: 8.5 by 11, handwritten, both sides. It is collected at the end.
- The instructors say to spend more time on the topics after the midterm, because those have not been tested yet. Everything else can still appear.
- Every question shows code or a design you have not seen. It asks what is wrong, what you would change, and why.
- This page follows the lectures in order. Each idea has a plain explanation, a small problem, a fix and the exact exam term.
- The code here is new. None of it comes from the slides.
- For more detail, use the [midterm review](05-exam-review.md), the [cheat sheet](06-cheat-sheet.md) and the [question bank](02-questions.md).
- For a timed run, use [practice final 2](10-practice-final-2.md) after the instructors' practice final.
- For the sheet you bring to the exam, copy the [final cheat sheet](14-final-cheat-sheet.md) by hand.

## What the final looks like

This comes from the instructors' practice final (Piazza @364). They say the real exam may differ in length and topics, so treat the layout as likely and the topics as a sample.

### Layout

- There are four long problems worth 100 points in 150 minutes. That is 1.5 minutes a point.
- Plan 1.3 minutes a point, which leaves 20 minutes to check: 20 minutes for a 15-point problem, 32 for 25 points and 39 for 30 points.
- Each problem gives one piece of code or one set of requirements, then 5 to 10 small parts about it.
- The code is in a separate booklet. Answers go on the exam paper.
- No questions are answered during the exam. If something is unclear, write down what you assumed.

### The five kinds of answer

| Kind | Marks | What to do |
|---|---|---|
| True or false | +1 right, -0.25 wrong, 0 blank | Always answer. Even a coin flip gains on average. |
| Multiple choice | The mark if right, 0 if wrong | Always answer. |
| Multiple answer | +0.5 for each right pick, -0.25 for each wrong pick | Tick an option when you give it better than a one-in-three chance. |
| Justification | One or two sentences | Name the course term and point at a line. The boxes are small on purpose. |
| Code box | Valid TypeScript only | Pseudocode and descriptions earn nothing. Most answers are under 5 lines. |

### The shapes of problem

| Shape | What you are given | What you do | Method |
|---|---|---|---|
| Partition marking | A documented function and six tests. | Mark which tests fall in the same partition, then write a test for a partition nobody covers. | Section 6 |
| A signature change | Two classes and a change to one method's parameters. | Count the call sites, name the connascence, say what a missed call does, refactor, justify. | Section 1 |
| REST violations | A list of routes with sample responses. | Say whether a constraint is broken and prove it with a sequence of requests. | Section 10 |
| Pattern refactor | Code with type checks or status checks, and a feature request. | Describe the direct change, fill in the pattern, then say which classes a second feature touches. | Section 7 |
| Requirements to tests | A list of rules, half-written scenarios, a half-drawn data model and an interface. | Finish the scenarios and the model, then write the scenarios as mocha tests. | Sections 11 and 12 |

- The instructors' practice final uses these five shapes on partitioning, connascence, REST, Composite and modelling.
- [Practice final 2](10-practice-final-2.md) uses the same layout on the other topics: testability and doubles, API change, State and Decorator, and qualities.
- [Practice final 3](12-practice-final-3.md) repeats the instructors' five shapes part for part, on new code, for a second run at the same method.
- Do the instructors' practice final first, on paper and timed. Then do practice final 3, then practice final 2.

## What to study first

This ranks the sections by how likely each is to fill a whole problem on the final. It is my estimate, not the instructors' list. It assumes the exam asks about the main ideas and not the small details.

The ranking uses four pieces of evidence.

1. What the instructors' practice final tests.
2. The instructors' advice to spend more time on topics after the midterm, because those have not been tested yet.
3. Which topics had a lab or a project deliverable.
4. The list of topics on the course review deck.

If you are short of time, follow this order and not the lecture order.

### Almost certain: a whole problem each

| Rank | Topic | Read | Why | You are ready when you can |
|---:|---|---|---|---|
| 1 | Scenarios, data models and tests from a specification | [Section 11](09-final-review.md#11-describing-the-system-before-coding-modelling) and [Section 12](09-final-review.md#12-turning-a-model-into-checkable-behaviour-specification) | 30 points on the practice final. After the midterm. Labs 9 and 10 and D4. | Finish a Given, When, Then. Fill in properties and cardinalities. Write a mocha test from an interface. |
| 2 | REST | [Section 10](09-final-review.md#10-designing-web-requests-around-things-http-and-rest) | On the practice final. Left off the midterm on purpose. D4. | Explain the four methods and the four constraints. Prove a violation with a sequence of requests. Pick 400, 404 or 422. |
| 3 | Design patterns | [Section 7](09-final-review.md#7-making-a-likely-change-easier-design-patterns) | 30 points on the practice final. Lab 5. | Do the pre-analysis, fill in the pattern and say which classes a new feature touches, for Composite, Decorator and State. |
| 4 | Coupling and connascence | [Section 1](09-final-review.md#1-where-a-change-spreads-coupling) | On the practice final. The base of the whole course. | Count call sites. Name the type of connascence. Rewrite a parameter list as an object. |
| 5 | Choosing tests by partition | [Section 6](09-final-review.md#6-choosing-tests-that-catch-mistakes), first part | 15 points on the practice final. | List input and output partitions. Say which tests share one. Write a test for a missing one. |

### Likely: a problem or half a problem

| Rank | Topic | Read | Why | You are ready when you can |
|---:|---|---|---|---|
| 6 | Non-functional requirements | [Section 13](09-final-review.md#13-describing-qualities-such-as-speed-and-reliability-non-functional-requirements) | After the midterm and never tested. Not on the practice final, so the real exam may use it. | Turn "fast" into a measure, a threshold and a situation. Break one happy-path assumption and name the quality. |
| 7 | Designing for qualities | [Section 14](09-final-review.md#14-choosing-a-design-to-meet-those-qualities-architecture) | After the midterm and never tested. | Explain the cache and the 202 design. Say which quality each one helps and which it harms. Tell a dependency from a connector. |
| 8 | Testability, test doubles, DIP and LSP | [Section 4](09-final-review.md#4-making-code-easier-to-test-testability) and [Section 5](09-final-review.md#5-replacing-dependencies-safely-in-tests-test-doubles-dip-and-lsp) | Lab 4. The exam wants handwritten code, and a stub or a spy is easy to ask for. | Spot a hidden input and a hidden output. Pass dependencies in. Write a stub and a spy. Use the LSP table. |
| 9 | API design and change severity | [Section 9](09-final-review.md#9-designing-an-interface-that-can-change-safely-api-design-and-change) | Labs 6 and 7. It pairs with REST in one problem. | Name the four principles on a fragment. Label a change MAJOR, MINOR or PATCH. Turn a MAJOR change into a MINOR one. |

### Possible: a few marks inside another problem

| Rank | Topic | Read | You are ready when you can |
|---:|---|---|---|
| 10 | Cohesion and the three bindings | [Section 2](09-final-review.md#2-whether-each-part-has-one-job-cohesion) | Say why a class has low cohesion and what that costs. |
| 11 | Refactoring and code smells | [Section 3](09-final-review.md#3-improving-structure-without-changing-behaviour-refactoring-and-code-smells) | Name feature envy, a magic value and duplicate code, and give the fix for each. |
| 12 | Boundaries | [Section 8](09-final-review.md#8-keeping-business-rules-separate-from-outside-details-boundaries) | Say what belongs in the core and at the edge, and what a port is. |
| 13 | Coverage and test levels | [Section 6](09-final-review.md#6-choosing-tests-that-catch-mistakes), second part | Count the tests for full branch coverage. Say which level of test should catch a bug. |

### Unlikely: read once

| Rank | Topic | Read |
|---:|---|---|
| 14 | Software process | [Section 15](09-final-review.md#15-how-teams-organize-software-work-software-process) |
| 15 | The Lab 1 details and "Where REST fits poorly" | The end of [Section 10](09-final-review.md#10-designing-web-requests-around-things-http-and-rest) |

### How to spend the time

- Ranks 1 to 5: about 35 minutes each. Read the section's "Exam method", then do that problem on the instructors' practice final.
- Ranks 6 to 9: about 30 minutes each. Then do the matching problem on [practice final 2](10-practice-final-2.md).
- Ranks 10 to 13: about 10 minutes each. Read the "How to spot it" and "Trap" lines only.
- Ranks 14 and 15: 20 minutes in total.
- That is about 6 hours of reading and practice, before the two timed runs.

## Start here

If you have not reviewed past lecture 9, begin with **Part 1** below. It rebuilds the course's basic way of thinking about code changes before introducing the later material. Then go through **Part 2** in order. If you are short of time, use the ranking under **What to study first** above. The final is cumulative, so Part 1 still matters. Give most of your extra time to material after the midterm and to REST, which was excluded from it. Lectures 10–12 were within the midterm's scope.

### The course in one sentence

Most questions ask how to make a change easier to make and safer to check. First find where the change has to go. Then decide how to check it. Then check whether it breaks another part of the system.

### A two-part route through this page

| Study part | Lectures | Plain question | Sections |
|---|---:|---|---|
| **1. Rebuild the basics** | 1–9 | Where does a change spread, and how can I test it? | Course idea, §§1–6, then Adapter, Composite and Decorator in §7. |
| **2. Continue into system design** | 10–23 | How should parts connect, and how do we describe what the system must do? | State in §7, then §§8–15. Spend most time on post-midterm lectures and REST. |

Lecture 1 gives the course's main idea: software engineering manages the cost of future changes. The first part of this page explains that idea inside code and tests. The second part follows it outward to system boundaries, APIs, requirements and architecture.

### Part 1: rebuild the foundations

Read these in order. The bold term is the name to use in an exam answer.

1. **Coupling** asks how many parts must change together.
2. **Cohesion** asks whether each part has one clear job.
3. **Refactoring** changes the code's structure while keeping its behaviour the same.
4. **Testability** asks whether a test can choose the inputs and see the result.
5. **Test doubles and LSP** explain how to replace dependencies in tests and when a subtype can safely stand in for its parent.
6. **Strong tests** help choose examples and check code behaviour.
7. **Adapter, Composite and Decorator** give three ways to make a likely change local. State is in Part 2 because it first appears in lecture 10.

At the end of each section, pause and say what change is difficult in the example, where that change would land, and what the proposed fix makes easier. That is enough to keep the terms connected to their purpose.

### Part 2: add the later material

Start with the remaining pattern, **State**, then continue through boundaries, API design, REST, modelling, specifications, requirements and architecture. These topics move from organizing code to describing how a whole system should behave. Section 15, software process, is reader material and is marked for a brief pass at the end.

| Later topic | Plain question |
|---|---|
| State and boundaries | How can the core rules stay separate from files, networks and other details? |
| API design and REST | How can one part change without surprising its callers? |
| Models and specifications | How can we describe required behaviour precisely enough to check it? |
| Non-functional requirements and architecture | How should the design meet measurable qualities such as performance and durability? |

You do not need to know every term before starting. Each section gives the everyday meaning first, then the term the exam expects. When a term is unfamiliar, read its example and ask what change would make the example break.

### A short glossary before the details

- A **component** is one part of a program, such as a class, function or service.
- A **dependency** is something one part needs from another part.
- An **interface** is the small set of operations one part promises to provide.
- A **test double** is a stand-in used in a test instead of a real dependency.
- A **contract** says what a method needs and what it promises to do.
- A **scenario** describes what a user or another system does and what should happen.
- **LSP** is the substitution rule: code that expects a parent type should still work with a child type.
- **REST** is a way to structure web requests around named things and standard HTTP methods.

The [midterm review](05-exam-review.md) and [cheat sheet](06-cheat-sheet.md) are references when a term needs more practice. The [question bank](02-questions.md) is for trying exam-style questions after reading a section.

## How to answer a code question

When a question shows code, explain both what you see and why it matters. Use this order.

1. Answer what the question asks first: give the verdict, name, comparison or change.
2. Point to the code that supports your answer. Give a line number or quote a short fragment.
3. Name the course idea. If you are stuck on the jargon, explain it in everyday words first, then use the matching term from the section.
4. Explain the cost: what future change gets harder, how many places need edits, and whether a missed edit is caught before the program runs.
5. Show the fix. Write a few lines of TypeScript when the question asks for code.
6. Mention the fix's downside when it matters. A new interface or class can make one change easier but adds another piece to understand.

- Never write "this is bad design" alone. Always name the cost.
- For true or false, give the verdict first and the reason second.

## 1. Where a change spreads (coupling)

This section comes from [lecture 2](lectures/02-coupling.md).

### The words for cost

| Term | Plain meaning |
|---|---|
| **Software engineering** | Managing what a change costs as a system keeps growing. |
| **Magnitude** | How big a change is, roughly in lines of code. |
| **Footprint** | How far a change reaches: how many methods, classes or files. |
| **Coupling** | The ties between components: imports, calls, shared data, assumptions. |
| **Cohesion** | How well the code inside one unit belongs together. |

- Coupling should be low. It can never be zero, because parts with no ties cannot work together.
- Cohesion should be high.

### Explicit and implicit dependencies

**In plain words.** Some code depends on other code in a way the compiler can see. Some depends on it in a way that only shows when the program runs.

**Problem.**

```ts
type Ticket = { seat: string; price: number };

function label(t: Ticket): string {
  return t.seat;              // the compiler sees this use
}
function read(t: Ticket, key: string) {
  return (t as any)[key];     // "seat" is only a string here
}
read(ticket, "seat");
```

Rename `seat` to `seatNo`. `label` stops compiling, so you find it. `read(ticket, "seat")` still compiles and returns `undefined`.

**Fix.** Let the compiler check the key.

```ts
function read(t: Ticket, key: keyof Ticket) {
  return t[key];              // a wrong key no longer compiles
}
```

- **The reader's term.** An **explicit dependency** is one the compiler can see. An **implicit dependency** shows up only at run time.
- **How to spot it.** Look for a field name inside a string, or a `switch` on a string. Look for `obj[key]`, a row read by position, or a literal inside a test.
- **Trap.** Ask "if I change this, what tells me?" If the answer is "nothing until it runs", it is implicit, however small it looks.

### The three axes of coupling

| Axis | The question | How to lower the cost |
|---|---|---|
| **Degree** | How many components share the thing? | Share fewer interfaces. |
| **Locality** | How far apart are they? Two lines in one function are cheap. Two services are not. | Pull the shared code into one place. |
| **Strength** | How much work is it to change the tie? This is **connascence**. | Move the tie toward Name in the table below. |

### Connascence

**In plain words.** Two pieces of code must agree on something. Connascence names what they must agree on.

The table goes from cheapest to most expensive to change.

| Type | The two places must agree on | If you miss one place |
|---|---|---|
| **Name** | What something is called. | The build fails. |
| **Type** | The shape of the data. | The build fails. |
| **Value** | The meaning of a literal, such as `0.25`. | It runs and is wrong. |
| **Position** | The order of values. | It compiles and is wrong. |
| **Algorithm** | Doing the same computation the same way. | It runs and is wrong. |

**Problem.**

```ts
function reserve(start: number, end: number, room: number) {}

reserve(14, 201, 16);   // compiles: three numbers, wrong order
```

**Fix.** Name each value, so the order no longer matters.

```ts
function reserve(r: { room: number; start: number; end: number }) {}

reserve({ room: 201, start: 14, end: 16 });
```

- **The reader's term.** This is **connascence of position**. The fix weakens it to connascence of name.
- **How to spot it.** The same literal in several files is Value. A long argument list of one type is Position. Two places that each do half of one job, such as writing and reading a file format, is Algorithm.
- **Trap.** When several types are true, answer with the strongest one. The order is Name, Type, Value, Position, Algorithm.

### Exam method: a signature change

The exam shows a method, its callers and a change to the method's parameters. Work through it in this order.

1. **Degree.** Count the call sites that must be edited. Count calls, not methods. A call inside a loop is one call site.
2. **Type of connascence.** Parameters reordered or inserted is Position. A literal with a shared meaning is Value. A renamed method is Name.
3. **A missed call.** Look at the types of the arguments that moved.
    - Same types, such as three strings: it compiles, it runs, and it is wrong with no error.
    - Different types: the compiler flags it.
4. **Refactor.** Replace the parameter list with one object parameter. Write the new signature. Then rewrite each call line with named keys.
5. **Justify.** The callers now agree on names, not on order. A misspelt or missing key fails to compile, and the order of keys does not matter. Position has become Name.

```ts
// before: three strings in a fixed order
book(memberId: string, classId: string, mat: string): void

// after: one object, so the order no longer matters
book(b: { memberId: string; classId: string; mat: string }): void

desk.book({ classId: "yoga-7", memberId: "m4", mat: "blue" });
```

- **Trap.** "It will throw an error" is usually wrong for swapped strings. The wrong value is stored or looked up, and nothing fails.

## 2. Whether each part has one job (cohesion)

This section comes from [lecture 3](lectures/03-cohesion-refactoring.md).

### Cohesion and the three bindings

**In plain words.** A function or class should do one job. A line that has nothing to do with that job should move out.

**Problem.**

```ts
function closeDay(sales: number[], staff: Staff[]) {
  const total = sales.reduce((a, b) => a + b, 0);  // 1
  const best = Math.max(...sales);                 // 2
  for (const s of staff) s.clockOut();             // 3
  return { total, best };                          // 4
}
```

Lines 1, 2 and 4 share data. Line 3 shares no data with them and needs no fixed order. It only runs in the same function.

**Fix.** Move line 3 out. Each function now has one job.

```ts
function summarise(sales: number[]) {
  const total = sales.reduce((a, b) => a + b, 0);
  const best = Math.max(...sales);
  return { total, best };
}
function clockOutAll(staff: Staff[]) {
  for (const s of staff) s.clockOut();
}
```

A **binding** is something two lines share. Check all three for a pair of lines.

| Binding | Two lines have it when | Quick test |
|---|---|---|
| **Data** | They read or write the same data. | Is the same variable or object in both lines? |
| **Logic** | They run because the same condition held. | Are both in the same `if` block, or both outside every `if`? |
| **Order** | They must run in a fixed sequence. | Does swapping them break something? |

- **The reader's term.** **Cohesion** is how focused a unit is on one complete task. The reader's prose says **timing** for the order binding. Both words mean the same.
- **How to spot it.** A `Util` class. A field that only a few methods use. A line that shares almost nothing with the lines around it.
- **Trap.** Low cohesion and high coupling cost different things. Low cohesion means you must read unrelated code first, and an edit can break an unrelated feature. High coupling means the edit lands in many places, and one is easy to miss.

## 3. Improving structure without changing behaviour (refactoring and code smells)

This section comes from [lecture 3](lectures/03-cohesion-refactoring.md) and [lecture 4](lectures/04-refactoring.md).

### Refactoring

**In plain words.** You change how the code is arranged without changing what it does, so that the next change is easier.

1. Make sure all tests pass. Then a later failure can only come from your change.
2. Look at the coupling and the cohesion.
3. Choose a refactoring.
4. Apply it.
5. Run the tests again. This checks the behaviour is the same.
6. Repeat until the change you want lands in one place.

- **The reader's term.** **Refactoring** is a predictable, meaning-preserving transformation of code. It adds no feature and fixes no bug.
- **Do not refactor** when tests are failing or a deadline is close. Do not refactor code that should be rewritten. Do not refactor while fixing a bug, or only because a schedule says so.
- **Do refactor** when you see a warning sign, just before or after adding a feature, and during code review.
- **Names to recognise.** Rename, move, extract method, extract class, extract interface, pull up, push down, replace magic number with a constant, replace inheritance with delegation.
- **Trap.** "Refactor while fixing the bug, since the file is open" is false. A bug fix changes behaviour on purpose. Mixing the two hides which change did what.

### Feature envy

**In plain words.** A method spends its time reaching into another object's parts, so it is in the wrong class.

**Problem.**

```ts
class Receipt {
  constructor(private cart: Cart) {}
  total(): number {
    let sum = 0;
    for (const i of this.cart.items) sum += i.price * i.qty;
    return sum - this.cart.coupon.amount;
  }
}
```

**Fix.** Move the work to the class that owns the data.

```ts
class Cart {
  total(): number { /* the same loop, using its own fields */ }
}
class Receipt {
  constructor(private cart: Cart) {}
  total(): number { return this.cart.total(); }
}
```

- **The reader's term.** A **code smell** is a sign in the code that a change will be hard. This smell is **feature envy**. The **Law of Demeter** gives the cue: a long chain of dots through another object.
- **How to spot it.** A chain such as `this.cart.coupon.amount`. A method that uses another class's fields more than its own.
- **Trap.** The cost is coupling to the other class's insides. Say that a change inside `Cart` would force a change in `Receipt`.

### Magic values

**In plain words.** A number or string that means something is typed straight into the code, in more than one place.

**Problem.**

```ts
// fees.ts
const fee = daysLate * 0.25;
// notice.ts
const text = `You owe ${daysLate * 0.25} dollars.`;
```

**Fix.** Write it once and give it a name.

```ts
export const LATE_FEE_PER_DAY = 0.25;
```

- **The reader's term.** A **magic value** creates **connascence of value**. The refactoring is **replace magic number with a constant**.
- **How to spot it.** The same literal in two files. A bare number with no name.
- **Trap.** The same fragment can be asked about as a smell or as a connascence type. Read which word the question uses.

### Almost-duplicate code and the template method

**In plain words.** The same steps are copied into several classes with one small difference.

**Problem.**

```ts
class PdfExport {
  run(rows: string[]) { log("start"); writePdf(rows); log("done"); }
}
class CsvExport {
  run(rows: string[]) { log("start"); writeCsv(rows); log("done"); }
}
```

**Fix.** The parent owns the order. Each child fills in the one step that differs.

```ts
abstract class Export {
  run(rows: string[]): void {
    log("start");
    this.write(rows);        // the only step a child supplies
    log("done");
  }
  protected abstract write(rows: string[]): void;
}
```

- **The reader's term.** **Almost-duplicate code** is **connascence of algorithm**. Moving shared code to the parent is **pull up**. A parent method that fixes the sequence and calls one abstract step is a **template method**.
- **How to spot it.** Two methods with the same first and last lines and a different middle.
- **Trap.** Giving the parent only helper methods is not enough. Suppose each child still calls start, body and end itself. Then the sequence is still copied, and a new child can forget a step.

### Words about when to refactor

| Term | Plain meaning |
|---|---|
| **Technical debt** | The extra cost of a later change because of an earlier shortcut. Not all of it is bad. |
| **Rule of three** | The first time, do it simply. The second time, note the copy. The third time, refactor. |
| **Emergent design** | You learn which abstractions fit as the system grows, and refactoring adds them. |

- There are three signs a change will be hard. The same edit is needed in several places. The edit will collide with a teammate's work. The code is too hard to understand.

## 4. Making code easier to test (testability)

This section comes from [lecture 5](lectures/05-testability.md).

### Controllability

**In plain words.** A test can only check code if it can choose every input the code uses.

**Problem.**

```ts
function isOpen(): boolean {
  const hour = new Date().getHours();   // the code finds this itself
  return hour >= 9 && hour < 17;
}
```

A test run at noon cannot check the "closed at 20:00" case.

**Fix.** Pass the input in.

```ts
function isOpen(now: Date): boolean {
  const hour = now.getHours();
  return hour >= 9 && hour < 17;
}
```

- **The reader's term.** **Controllability** is how far a test can set the inputs and state that the code under test depends on.
- **How to spot it.** `new Date()`, `Date.now()`, `Math.random()`, a global variable, a real file or database, or `new Something()` inside the method.
- **Trap.** Controllability is about what goes in. Do not use it to describe a result the test cannot see.

### Observability

**In plain words.** A test can only check code if it can see what the code produced.

**Problem.**

```ts
function addPoints(spent: number): void {
  const points = Math.floor(spent / 10);
  console.log(`Added ${points} points`);   // only printed
}
```

**Fix.** Return the result as a value.

```ts
function pointsFor(spent: number): number {
  return Math.floor(spent / 10);
}
```

- **The reader's term.** **Observability** is how far a test can inspect the results and effects that the code under test produces.
- **How to spot it.** A `void` return. A result that is only printed. A write to a file, a database or a private field that nothing reports.
- **Trap.** Answer the two axes separately. A method can return its result and still read the clock. Then observability is fine and controllability is not.

### Contracts and writing the test first

**In plain words.** Write down what a method needs and what it promises. Then write the test from that, before the code.

**Problem.**

```ts
class Tank {
  private litres = 0;
  /** REQUIRES: amount > 0.
   *  EFFECTS: the tank holds `amount` more litres. */
  fill(amount: number): void { this.litres += amount; }
}
```

The test cannot check the EFFECTS line. `litres` is private and nothing reports it.

**Fix.** Add a read-only query for the state the contract promises. Then the test can be written.

```ts
// added to Tank:  level(): number { return this.litres; }

const tank = new Tank();            // given an empty tank
tank.fill(5);                       // when it is filled with 5
expect(tank.level()).to.equal(5);   // then it holds 5
```

- **The reader's term.** A **contract** has REQUIRES, MODIFIES and EFFECTS. REQUIRES is the **precondition**: what must be true before the call. EFFECTS is the **postcondition**: what the method promises afterwards. An **invariant** is what must always hold.
- **Test-driven development (TDD).** Write a failing test, make it pass, then refactor.
- **How to spot it.** A promise in the comment that no public method lets a test check.
- **Trap.** Do not fix this by making the field public. Add a read-only query, and only for the promised state.

## 5. Replacing dependencies safely in tests (test doubles, DIP and LSP)

This section comes from [lecture 6](lectures/06-test-doubles-dip-lsp.md).

### Dependency inversion

**In plain words.** Code that builds its own helper objects cannot be handed different ones in a test.

**Problem.**

```ts
class FrostAlert {
  run(): void {
    const temp = new WeatherApi().currentTemp();   // hidden input
    if (temp < 0) new SmsGateway().send("Frost");  // hidden output
  }
}
```

**Fix.** Depend on interfaces. Pass the real objects in through the constructor.

```ts
interface TempSource { currentTemp(): number; }
interface Sms { send(text: string): void; }

class FrostAlert {
  constructor(private temps: TempSource, private sms: Sms) {}
  run(): void {
    if (this.temps.currentTemp() < 0) this.sms.send("Frost");
  }
}
```

- **The reader's term.** The **dependency inversion principle (DIP)** says to depend on abstractions, not on implementations. Here the abstraction is the interface.
- **How to spot it.** `new` of a network, database, clock or mail class inside a method.
- **Trap.** The real program still uses the real classes. It passes them in: `new FrostAlert(new WeatherApi(), new SmsGateway())`. The cost is one more layer.

### Stub and spy

**In plain words.** In a test, a stand-in object replaces the real helper. The test then chooses what comes in and sees what goes out.

**Example.**

```ts
const cold: TempSource = { currentTemp: () => -5 };   // stub

class SpySms implements Sms {
  sent: string[] = [];
  send(text: string): void { this.sent.push(text); }  // spy
}

const spy = new SpySms();
new FrostAlert(cold, spy).run();
expect(spy.sent).to.deep.equal(["Frost"]);
```

- **The reader's term.** A **test double** stands in for a dependency. A **stub** controls what the dependency gives back, which helps controllability. A **spy** records what the code sent out, which helps observability.
- **When to use one.** Only when the real dependency is uncontrollable (a clock, a bank), unobservable, or unsafe or slow (real money, the network). Otherwise use the real thing.
- **The three costs.** Another layer in the design. The double can drift from the real class. The real class still needs its own tests.
- **Trap.** Do not swap them. The stub fixes inputs. The spy shows outputs. One object can be both.

### Liskov substitution

**In plain words.** Code that works with a parent class must keep working when it is handed a child class.

**Problem.**

```ts
class Mailbox {
  protected items: string[] = [];
  /** Accepts any text and stores it. */
  put(text: string): void { this.items.push(text); }
}
class ShortMailbox extends Mailbox {
  put(text: string): void {
    if (text.length > 10) throw new Error("too long");
    super.put(text);
  }
}
```

Any code that calls `box.put("a long message")` on a `Mailbox` now throws when the box is a `ShortMailbox`.

**Fix.** Do not extend. Hold a `Mailbox` inside a separate class. Or write the length limit into `Mailbox`'s own contract.

| | The child weakens it | The child strengthens it |
|---|---|---|
| **Precondition** (what the method needs) | Fine. The child accepts more inputs. | **Violation.** The child refuses an input the parent took. |
| **Postcondition** (what the method promises) | **Violation.** The child does less than the parent promised. | Fine. The child promises more. |

- **The reader's term.** The **Liskov substitution principle (LSP)**: a subclass must not break the expectations set by its superclass. The table is the **LSP methods rule**.
- **How to spot it.** `extends`, plus a child method with an extra `if (...) throw`. Or a child that skips something the parent did.
- **Trap.** Compiling proves nothing here. The compiler checks the shape, not the contract. A test double is a subtype of its interface, so the same rule decides whether a double is valid.

## 6. Choosing tests that catch mistakes

This section comes from [lecture 7](lectures/07-test-robustness.md) and [lecture 12](lectures/12-api-design-evolution.md).

### Equivalence classes and boundary values

**In plain words.** You cannot test every input. Group the inputs the spec treats the same way. Test one from each group. Then test the values at each edge.

```ts
/** Ages 0 to 12 pay "child". Ages 13 to 64 pay "adult".
 *  Ages 65 to 120 pay "senior".
 *  Throws RangeError below 0 or above 120. */
declare function fare(age: number): string;
```

**Problem.** A suite tests ages 20, 30 and 40. All three are in one group, so two of the tests are repeats and most of the spec is untested.

**Fix.**

1. List the input classes. Valid is 0 to 120. Invalid is below 0. Invalid is above 120.
2. List the output classes. They are "child", "adult", "senior" and `RangeError`. An error counts as an output.
3. Pick one value per class: -5, 6, 30, 80, 130. One value can cover an input class and an output class.
4. Add both sides of every edge: -1 and 0, 12 and 13, 64 and 65, 120 and 121. Bugs gather at edges, such as `>=` typed as `>`.

- **The reader's term.** An **equivalence class** is a set of values the spec treats the same way. The method is **equivalence class partitioning (ECP)**. It is **black-box**: it works from the spec, not the code.
- **How to spot it.** The words "partition", "equivalence class", "boundary value", or "which values would you test".
- **Trap.** A value in the middle of a class, such as 30, is not a boundary test. Values outside the parameter type, such as the string "30", are not tested at all.
- The deck tests the value on each side of an edge. If a question asks for three values at an edge, give the one before it, the edge and the one after it.

### Exam method: which tests share a partition

The exam gives a documented function and a few tests. It asks which tests fall in the same partition, once by input and once by output. The two answers are different.

**Input partitioning** looks only at the arguments.

1. For each parameter, list its classes: valid, and one class for each way of being invalid. A parameter with a fixed set of values, such as `"adult" | "child"`, has one class per value.
2. Multiply the counts across parameters. Three classes times two values is six input partitions.
3. Two tests share an input partition when every argument falls in the same class.

**Output partitioning** looks only at the result.

1. List every different result the comment promises. Each returned value or range is one. Each kind of error is one.
2. Two tests share an output partition when they expect the same result.

```ts
/** A swim costs $4 for a child and $7 for an adult.
 *  Lengths must be positive. More than 80 lengths is refused.
 *  @throws RangeError if lengths is not positive
 *  @throws TooManyError if lengths is above 80 */
declare function swimFee(lengths: number, who: "adult" | "child"): number;

/* T1 */ expect(swimFee(10, "adult")).to.equal(7);
/* T2 */ expect(swimFee(30, "adult")).to.equal(7);
/* T3 */ expect(swimFee(20, "child")).to.equal(4);
/* T4 */ expect(() => swimFee(0, "child")).to.throw(RangeError);
```

| View | Partitions | Who shares |
|---|---|---|
| Input | Lengths has 3 classes (not positive, 1 to 80, above 80). Who has 2. That makes 6. | T1 and T2 share (valid, adult). T3 and T4 are each alone. |
| Output | $4, $7, `RangeError`, `TooManyError`. That makes 4. | T1 and T2 share $7. T3 and T4 are each alone. |

- A test for an uncovered input partition: `expect(() => swimFee(90, "adult")).to.throw(TooManyError);`. It also covers the missing output partition.
- **Trap.** Do not split the inputs by the result they lead to. A result is an output partition. Split inputs only by what the comment says about the inputs themselves.
- **Trap.** When the question says "mark the other tests in the same partition", a test that is alone gets "None".

### Coverage

**In plain words.** Coverage says how much of the code the tests ran. It does not say the tests checked anything.

```ts
function price(base: number, member: boolean, rush: boolean) {
  let p = base;
  if (member) {
    p -= 5;
  }
  if (rush) {
    p += 10;
  }
  return p;
}
```

Take one test, `price(100, true, true)`.

| Coverage | What it counts | This one test | Tests needed for 100% |
|---|---|---|---|
| **Line** or **statement** | Lines or statements that ran. | 100% | 1 |
| **Branch** | Each outcome of each `if`, true and false. | 50% | 2 |
| **Path** | Each combination of outcomes. | 25% | 4 |

- **The reader's term.** Coverage is **glass-box**: it looks at the code. ECP says what to test. Coverage says what ran.
- **How to spot it.** "How many tests for full branch coverage?" Count the `if`s and check whether they are separate or one `else if` chain.
- **An `else if` chain is different.** One test goes down one branch only. So every kind of coverage needs one test per branch.
- **Trap.** High coverage does not mean correct code. Coverage ignores wrong answers. It is fooled by tests with no assertion. It ignores the input space. It can be gamed to meet a threshold.

### What makes a suite strong

A strong suite fails when the code is wrong. It has four properties.

- The right inputs: every behaviour in the spec has a test.
- Precise checks: each test would notice a wrong answer.
- Reliable results: the same result on every run.
- Coverage of most of the behaviour in the code.

Tests written from the spec come first. Tests that follow the shape of the code come last, after the code exists.

### Test levels

| Level | What it tests | How many | Cost and benefit |
|---|---|---|---|
| **Unit** | One function, with doubles for its dependencies. | Most | Fast. Points straight at the fault. Only checks behaviour in isolation. |
| **Integration** | The core with a real adapter on a real resource, such as a temp file. | Several per boundary | Checks the translation in and out. |
| **End-to-end** | The whole system, the way a user runs it. | A few | Realistic. Slow, hard to write, and one failure has many possible causes. |

- Test each thing at the narrowest level that can see the bug. Then tests do not fail for the wrong reason.

## 7. Making a likely change easier (design patterns)

This section comes from [lecture 8](lectures/08-patterns-adapter-composite.md), [lecture 9](lectures/09-patterns-composite-decorator.md) and [lecture 10](lectures/10-patterns-state.md).

### The four questions for any pattern

A **design pattern** is a known solution to a design problem that keeps coming back. The exam expects all four answers, in this order.

1. **Change.** Which decision is likely to vary? Example: new kinds of add-on.
2. **Pain.** Where does that hurt today? **Scatter** means the same edit in many places, which is a coupling problem. **Tangle** means the edit is mixed into unrelated code, which is a cohesion problem.
3. **Mechanism.** Name three parts. The **abstraction** is the interface that gives the decision one home. The **oblivious caller** uses that interface and never names a concrete class. The **trigger** is who calls the interface method, and when.
4. **Cost.** What was added? Usually one class per kind and one more layer to read. Say whether it was worth it.

- A pattern helps when change is likely, when several variants already exist, or when coupling hurts.
- A pattern hurts when requirements are stable, when there is only one case, or when the abstraction costs more than it saves.

### Adapter

**In plain words.** Two classes do the same job with different method names, and the caller has to know both.

**Problem.**

```ts
function totalStock(n: NorthDepot, s: SouthDepot): number {
  return n.countUnits() + s.inventory().length;
}
```

**Fix.** One interface for the caller. One small class per depot translates.

```ts
interface StockSource { units(): number; }

class SouthAdapter implements StockSource {
  constructor(private depot: SouthDepot) {}
  units(): number { return this.depot.inventory().length; }
}
function totalStock(sources: StockSource[]): number {
  return sources.reduce((sum, s) => sum + s.units(), 0);
}
```

- **The reader's term.** **Adapter** converts the interface of a class into the interface the client expects. The roles are the interface, the adapter and the wrapped class.
- **How to spot it.** The class implements the client's interface and holds one object of a **different** class with different method names. Story words: third-party library, old API, convert units.
- **Trap.** The cost has two parts. There is one class per source. The shared interface can only carry what every source can supply.

### Composite

**In plain words.** Some things are single items. Some are groups of items. Every operation has to ask which one it has.

**Problem.**

```ts
function weightOf(x: Tool | Crate): number {
  if (x instanceof Tool) return x.kg;
  let sum = 0;
  for (const inner of x.contents) sum += weightOf(inner);
  return sum;
}
```

**Fix.** One interface. A single item answers for itself. A group asks each thing inside it.

```ts
interface Item { weight(): number; }

class Tool implements Item {
  constructor(private kg: number) {}
  weight(): number { return this.kg; }
}
class Crate implements Item {
  private contents: Item[] = [];
  add(i: Item): void { this.contents.push(i); }
  weight(): number {
    return this.contents.reduce((s, i) => s + i.weight(), 0);
  }
}
```

- **The reader's term.** **Composite** builds a tree and lets the client treat one object and a group the same way. **Component** is the shared interface. **Leaf** is one object. **Composite** holds components, and a child can itself be a composite.
- **How to spot it.** The class implements the interface and holds an **array** of that same interface. Story words: tree, folders and files, groups inside groups, the total of everything under it.
- **Trap.** A new kind of node is cheap: one class. A new operation is expensive: a new method in the interface and in every class.

### Decorator

**In plain words.** Extras can be added to one object in any combination, and a subclass for every combination does not scale.

**Problem.**

```ts
class Ticket { price(): number { return 20; } }
class TicketWithMeal extends Ticket { /* +12 */ }
class TicketWithBag extends Ticket { /* +8 */ }
class TicketWithMealAndBag extends Ticket { /* +20 */ }
// a third extra doubles the number of classes again
```

**Fix.** Each extra wraps a ticket and changes its answer.

```ts
interface Ticket { price(): number; }

class BasicTicket implements Ticket {
  price(): number { return 20; }
}
class WithMeal implements Ticket {
  constructor(private inner: Ticket) {}
  price(): number { return this.inner.price() + 12; }
}
const t: Ticket = new WithMeal(new BasicTicket());   // 32
```

- **The reader's term.** **Decorator** adds behaviour to one object at run time, not to the class. A decorator is a component and has a component.
- **How to spot it.** The class implements the interface and holds **one** object of that same interface. It calls that object and changes the answer. Story words: add-ons, extras, wrap, chosen at run time.
- **Trap.** Know the costs. One class per extra. The order of wrappers can change the result and cannot be enforced. Long chains are hard to read. A wrapped object fails an `instanceof` check.

### State

**In plain words.** An object acts differently depending on a status, and every method repeats the same check of that status.

**Problem.**

```ts
class Door {
  private state = "closed";
  push(): void {
    if (this.state === "closed") this.state = "open";
    else if (this.state === "open") this.state = "closed";
    // "locked": nothing happens
  }
  // lock(), unlock() and knock() repeat the same if-chain
}
```

**Fix.** Each status becomes a class. The door forwards every event to its current state.

```ts
interface DoorState { push(door: Door): void; }

class Closed implements DoorState {
  push(door: Door): void { door.setState(new Open()); }
}
class Open implements DoorState {
  push(door: Door): void { door.setState(new Closed()); }
}
class Door {
  private state: DoorState = new Closed();
  setState(s: DoorState): void { this.state = s; }
  push(): void { this.state.push(this); }
}
```

- **The reader's term.** **State** lets an object change its behaviour when its internal state changes. The **context** (`Door`) holds one state and forwards every event. Each concrete state handles every event and calls `setState` to move on.
- **How to spot it.** Before the pattern: `switch (this.state)` or the same `if` chain in every method. After it: a held state object plus a `setState` method.
- **Trap.** Know the costs. One class per state. The transitions are spread over many classes. A new event touches every state class. `setState` has to be public.

### The Open/Closed Principle

**In plain words.** Adding new behaviour should mean adding a new class, not editing code that already works.

- **The reader's term.** The **Open/Closed Principle (OCP)**: code should be open for extension and closed for modification. You get there by depending on an abstraction and writing a new implementation of it.
- No design is open to every change. Every pattern makes one kind of change cheap and another expensive.

| Pattern | Cheap: one new class | Expensive: touches every class |
|---|---|---|
| Adapter | A new source. | A new method on the shared interface. |
| Composite | A new kind of node. | A new operation. |
| Decorator | A new extra. | A new property on the interface. |
| State | A new state. | A new event. |

- Before adding an extension point, ask three things. What will vary? What must stay stable for the code that depends on it? Is the variation really likely?
- **Trap.** "State makes a new state cheap and a new action cheap" is false. The new action is the expensive direction.

### Exam method: pre-analysis, refactor, post-analysis

The exam's pattern problem has three stages. The four questions at the top of this section are the content. This is the order they are asked in.

1. **Pre-analysis.** A feature must be added to the code as it is. List the edits with line numbers. Then name the pain: **scatter** (the same edit in several methods) and **tangle** (each method mixes every case).
2. **Refactor.** The interface is given. You fill in the class that uses it, and it must be **oblivious**: no `instanceof`, no status check, only calls through the interface. Then you write the new class for the feature, and the existing code must not change.
3. **Post-analysis.** A second feature is a new operation. Say which classes change in the old design and in the new one.

| Second feature | Old design | Pattern design |
|---|---|---|
| A new kind (a leaf, an extra, a state) | Every method that checks the kind. | One new class. |
| A new operation or event | The one class that holds the checks. | The interface and every class that implements it. |

- **Trap.** In the post-analysis, tick the interface too. A new method starts there.
- **Trap.** "Oblivious" fails the moment the class names a concrete type. A loop over `this.items` that calls `item.total()` is oblivious. A loop that asks `item instanceof Box` is not.

## 8. Keeping business rules separate from outside details (boundaries)

This section comes from [lecture 11](lectures/11-boundaries.md).

### Core, edge, port and adapter

**In plain words.** The rules of the business should not sit in the same function as the file reading. Kept apart, each can change without touching the other.

**Problem.**

```ts
// core/visits.ts
import * as fs from "fs";

export function canAddVisit(vet: string, day: string): boolean {
  const all = JSON.parse(fs.readFileSync("visits.json", "utf8"));
  const count = all.filter(
    (v: any) => v.vet === vet && v.day === day).length;
  return count < 8;
}
```

The rule "at most 8 visits a day" cannot be tested without a real file. Renaming a field in the file edits the rule's function.

**Fix.** The core states what it needs as an interface. A class at the edge reads the file.

```ts
// core/visits.ts: the port, in the core's own words
export interface VisitStore {
  countFor(vet: string, day: string): number;
}
export function canAddVisit(
  store: VisitStore, vet: string, day: string): boolean {
  return store.countFor(vet, day) < 8;
}
// edge/jsonVisitStore.ts implements VisitStore.
// It is the only file that imports fs.
```

| Term | Plain meaning |
|---|---|
| **Business logic** | The rules that make the system worth having. |
| **Core** | The code that holds the business logic. It imports nothing from outside and does no input or output. |
| **Edge** | Everything else: files, parsing, validation, configuration, other services. |
| **Port** | An interface the core owns, written in the core's own terms. |
| **Adapter** | A class at the edge that implements a port with real resources. |
| **Single responsibility principle (SRP)** | Each part has one reason to change. |

- Every dependency points inward, toward the core. This is dependency inversion again.
- **How to spot it.** `fs`, a database call, `fetch`, `process.argv` or message wording inside a function that also holds a rule.
- **The three costs of mixing.** Every change risks the others. No job can be tested alone. No job can be reused alone.
- **Testing each part.** Unit tests with a fake store cover the core. A few integration tests with a temp file cover the adapter. One or two end-to-end tests cover the wiring.
- **Trap.** This adapter is not quite lecture 8's. Here the core owns the interface. In the Adapter pattern the interface sits on the client's side of a foreign library.

## 9. Designing an interface that can change safely (API design and change)

This section comes from [lecture 12](lectures/12-api-design-evolution.md).

### The four design principles

An **API** is how two programs talk to each other. Once it is published, many clients depend on it. So the surface should change rarely, and the insides should change freely.

**Problem.**

```ts
class Playlist {
  public songs: string[] = [];             // exposed state
  /** Call sort() before first(). */
  first(): string { return this.songs[0]; }
  setMode(mode: string): void {}           // "loop"? "Loop"? "x"?
}
```

**Fix.**

```ts
type Mode = "loop" | "shuffle";

class Playlist {
  private songs: string[] = [];
  /** Returns the first title in A to Z order,
   *  or undefined when the playlist is empty. */
  first(): string | undefined { return [...this.songs].sort()[0]; }
  setMode(mode: Mode): void {}
}
```

| Principle | Ask this of the fragment | In the problem above |
|---|---|---|
| **Information hiding** | Is inside state exposed that callers should not touch? | `public songs` |
| **Obliviousness** | Must the caller know how the inside works to use it correctly? | "Call sort() before first()" |
| **Easy to use, hard to misuse** | Can the types stop a wrong call? | `mode: string` accepts anything |
| **Contract completeness** | Do the signature and the comment say what can go wrong? | Nothing says what `first()` returns when empty |

- **How to answer.** Write "Violates this principle because of this line. Fix: make it private, use a union type, or document the case."
- **Trap.** Start from the task, not the implementation. Ask what a developer should be able to do easily and what mistakes the API should prevent.

### Change severity

**In plain words.** Size a change by what the client has to do because of it.

| Level | What the client must do | Examples |
|---|---|---|
| **MAJOR** | Change their code. | A removed or renamed method. A new required parameter. A changed type. |
| **MINOR** | Nothing. There is something new they may use. | A new method. A new optional parameter. |
| **PATCH** | Nothing. The behaviour got better. | A small bug fix. A performance improvement. |
| **NONE** | Nothing. Clients cannot tell. | A refactoring of private code. |

- **Semantic versioning** writes a version as Major.Minor.Patch. Bump the number for the most severe change and reset the numbers after it.
- From 2.4.3, a MAJOR change gives 3.0.0, a MINOR change gives 2.5.0 and a PATCH gives 2.4.4.
- A release with several changes takes the most severe one.
- **Trap.** A bug fix is MAJOR when clients have come to rely on the bug. The worst kind of change keeps the signature and changes the meaning. Clients find out only at run time.
- The deck puts performance improvements under PATCH. The reader puts them under minor. Use the definitions given in the question.

### Turning a breaking change into a safe one

**In plain words.** Add the new thing beside the old thing, so old callers keep working.

**Problem.** Version 2.4.3 has `search(text)`. The next release adds a required parameter.

```ts
function search(text: string, limit: number): string[] {
  return index.find(text).slice(0, limit);
}
search("owl");   // an old call: it no longer compiles. MAJOR.
```

**Fix.** Give the new parameter a default.

```ts
function search(text: string, limit = 20): string[] {
  return index.find(text).slice(0, limit);
}
search("owl");      // the old call still works. MINOR.
search("owl", 5);   // new callers may pass a limit
```

| The MAJOR change | The MINOR rewrite |
|---|---|
| A new required parameter. | Make it optional with a default. |
| A renamed method. | Add the new name. Keep the old one and have it call the new one. |
| A changed return value or error. | Add a new method or an optional parameter for the new behaviour. |

- For a REST route, ship the breaking version as `/v2/...` beside the old route. Mark the old route as deprecated. Remove it once every client has moved.

## 10. Designing web requests around things (HTTP and REST)

This section comes from Lab 1, [lecture 13](lectures/13-rest-api-design.md) and [lecture 15](lectures/15-rest-api-design-cont.md).

### Requests, responses and status codes

- A **request** has a method, a path, a query, headers and a body. The body may be empty.
- A **response** has a status, headers and a body.
- The first digit of the status gives the class. 2XX means it worked. 4XX means the client's request was the problem. 5XX means the server failed.

| Code | Meaning |
|---|---|
| 200 | It worked. The result is in the body. |
| 201 | It worked and a new thing now exists. |
| 204 | It worked. There is nothing to send back. |
| 400 | The body could not be read at all. |
| 404 | Nothing is at that address. |
| 422 | The body was read, but its contents break a rule, such as a missing field. |
| 500 | The server failed. |

### The four methods

| Method | Meaning | Body | Same result if sent twice |
|---|---|---|---|
| **GET** | Give me what is at this URL. It never changes data. | No | Yes |
| **PUT** | Store this at this URL and replace what is there. | Yes | Yes |
| **POST** | Here is data. Do something with it. Often it creates a thing and the server picks the address. | Yes | No |
| **DELETE** | Remove what is at this URL. | No | Yes |

- **Idempotent** means sending the request twice leaves the same state as sending it once.
- PUT creates when the client picks the address. POST creates when the server picks it.

### Model things, not actions

**In plain words.** A URL should name a thing. The method is the verb. An action becomes a thing you can store.

**Problem.**

```text
POST /parkCar?spot=12        the action is in the URL
GET  /spots/more             the server must remember your place
```

**Fix.**

```text
PUT /spots/12/stays/s-7f3a   body: {"plate": "ABC 123"}
GET /spots?from=40           the request says where to start
```

- Parking a car became a "stay", which is a thing with its own address.
- The client picks the stay's id. So if the request is sent twice, the same stay is stored again and nothing changes. The first call returns 201 and a resend returns 200.
- **The reader's term.** A **resource** is a thing named by a **URI**. A **collection** is a list of resources, such as `/spots`.
- **How to spot it.** A verb in the path. A path such as `/next` or `/more`. A POST for something a client may resend.
- **Trap.** Design with a table: one row per resource, one column per method. Some cells are refused on purpose. PUT on a collection would replace the whole list.

### The four constraints

| Constraint | Meaning | The check | Broken by |
|---|---|---|---|
| **Uniform Interface** | Only the standard methods, with their standard meaning. Status codes report the outcome. | Would a general HTTP tool understand this request? | `POST /parkCar` |
| **Idempotency** | A resend leaves the same state. True for GET, PUT and DELETE. | What happens if the client sends it again? | POST to start a stay |
| **Statelessness** | Each request carries all the server needs. The server keeps resources, not what each client did. | Could a different server answer this request? | `GET /spots/more` |
| **Connectedness** | Responses link to related resources. | Does the client ever build a URL itself? | A response that returns only ids |

- **Trap.** `/more` breaks Statelessness. Returning only ids breaks Connectedness. The reader puts both under statelessness, so use the deck's two names when asked which constraint is broken.

### Exam method: prove a violation with requests

The exam gives a list of routes and asks whether one constraint is broken. "Yes" earns little alone. The marks are for a short sequence of requests that shows it.

| Constraint | The sequence that proves a violation |
|---|---|
| **Idempotency** | Send the same GET, PUT or DELETE twice and show the state differs after the second. A PUT that adds to a value is the usual case. |
| **Statelessness** | Send the same request twice and show the answer depends on an earlier request, such as a `/next` route. |
| **Connectedness** | Start at the top route and follow the responses. Stop at the first response that has no link to the resource you need next. A response with only ids already breaks it, because the client must build the URL itself. |
| **Uniform Interface** | Point at the verb in a path, or at a method used against its meaning, such as a GET that changes data. |

```text
PUT /carts/c9/items/pen          body {"count": 2}   → 200 {"count": 2}
PUT /carts/c9/items/pen/extra    body {"add": 1}     → 200 {"count": 3}
PUT /carts/c9/items/pen/extra    body {"add": 1}     → 200 {"count": 4}
```

- The last two requests are identical and the state changed twice, so this PUT is not idempotent.
- When the answer is "no violation", justify it the same way: show the sequence and say why the state or the path is fine.
- **Trap.** Idempotency is about the state on the server, not the response. A second DELETE that returns 404 is still idempotent.
- **Trap.** Check connectedness on the responses, not the routes. A route can exist and still be unreachable when no response links to it.
- The instructors set the definition for the exam on Piazza @379: responses include links to related resources, so the client follows them and never needs to know how a URL is built. Returning only ids is a violation.

### Where REST fits poorly

REST fits things you store and change. It is awkward for four kinds of need.

- Live updates that the server must push to clients.
- Commands to hardware, such as "open the gate".
- Computed answers, such as a price quote.
- Steps that must succeed together, such as reserve and pay.

### Lab 1: the path of a request

| Term | Plain meaning |
|---|---|
| **Route** | A method plus a path pattern, registered once at startup. |
| **Handler** | The function stored with a route. It runs for every matching request. |
| **Path parameter** | A named piece of the path, such as `:id`, read as `req.params.id`. |
| **Middleware** | Code that runs on every request before any handler, such as `express.json()`. |

### Lab 1: a missing await

**In plain words.** An async call that is not awaited can fail later, after the code has already moved on.

**Problem.**

```ts
async function nightly(): Promise<void> {
  saveReport();                   // returns a Promise, not awaited
  console.log("Report saved.");   // prints even if saving fails
}
```

**Fix.** Write `await saveReport();` so a failure stops the function at that line.

- **How to spot it.** A call to an `async` function with no `await` and no `return` in front of it.
- **Trap.** The compiler does not catch a missing `await`. The failure becomes a rejected Promise that nothing handles.

## 11. Describing the system before coding (modelling)

This section comes from [lecture 16](lectures/16-modelling-specification.md), [lecture 17](lectures/17-modelling-scenarios.md) and [lecture 18](lectures/18-modelling-data.md).

The examples use one made-up request.

- A vet clinic books visits.
- Each vet takes at most 8 visits a day.
- A pet cannot have two visits at the same time.
- An owner can cancel a visit up to 24 hours before it starts.

### The four representations

| Representation | What it is | How it is checked |
|---|---|---|
| **Requirements** | The client's needs in plain language. | The client reads them. |
| **Model** | The classes, operations and rules the requirements imply. It never says how. | A walkthrough by hand. |
| **Specification** | The precise documentation and the tests. | It is what the code is checked against. |
| **Code** | The implementation. | The tests from the specification run against it. |

- The model decides what gets specified. The specification decides what gets tested.

### Building a model from a request

1. **Extract.** Pick out candidate classes, fields, operations and rules from the text.
2. **Shape.** Decide who owns what, and which class enforces each rule.
3. **Evaluate.** Trace scenarios through the model.
4. **Revise or ask.** Fix the model, or record the open case as a decision or a question for the client.

| In the request | Usually becomes | Clinic example |
|---|---|---|
| A noun | A class or a field | visit, vet, pet |
| A verb that someone does | An operation | book, cancel |
| A limit, a condition or a consequence | A rule | at most 8 a day |

| Ask about a noun | Then it is | Clinic example |
|---|---|---|
| Is it only a value of something else? | A **field** | A visit's start time |
| Does it have its own data, or rules about how it changes? | A **class** | A visit |
| Can it always be computed from other state? | An **operation** | How many visits a vet has today |

### Ownership and encapsulation

**In plain words.** A rule can only be kept if every way of breaking it goes through the class that checks it.

**Problem.**

```ts
class DaySchedule {
  visits: Visit[] = [];     // anyone can push a 9th visit
}
```

**Fix.** The class that the rule is about owns the operation.

```ts
class DaySchedule {
  private visits: Visit[] = [];
  book(v: Visit): boolean {
    if (this.visits.length >= 8) return false;
    this.visits.push(v);
    return true;
  }
}
```

- **The reader's term.** **Ownership** asks whether A controls B's lifetime. If yes, A creates B itself, which is **composition**. If no, A is given a B made elsewhere, which is **association**.
- **Encapsulation** asks whether a rule about A depends on B. If yes, every operation that could break the rule must be on A.
- **Trap.** Putting `book` on `Visit` is wrong here. The rule is about the day's schedule, so the schedule must hold the operation.

### Four kinds of rule in a specification

| Kind | Plain meaning | Tested? |
|---|---|---|
| **Invariant** | Always true about the object between operations. | Yes |
| **Precondition** | Must be true before the call. Meeting it is the caller's job. | No |
| **Postcondition** | What the operation guarantees afterwards, including what does not change. | Yes |
| **Exceptional case** | Something the operation checks itself, and the result it gives when it cannot go ahead. | Yes |

```ts
/** Visits for one vet on one day.
 *  Always true: at most 8 visits,
 *  and no pet has two visits at one time. */       // invariant
interface DaySchedule {
  /** Books a visit.
   *  @param petId a valid pet id; not checked.     // precondition
   *  @returns { ok: true }: the visit is added
   *  and no other visit changes.                   // postcondition
   *  Otherwise { ok: false, reason } and nothing
   *  changes: "day-full" or "pet-busy". */         // exceptional
  book(petId: string, start: Date): BookResult;
}
```

- **How to spot each.** "Not checked" marks a precondition. A reason code in the result marks an exceptional case. "No other visit changes" is the part of the postcondition that says what stays the same.
- One sentence can give two rules. "At most 8 visits a day" is an invariant on the schedule and an exceptional case, "day-full", on `book`.
- **Trap.** Do not write a test for a broken precondition. The behaviour is not specified. Input that the operation checks and answers is an exceptional case, and it is tested.

### Walkthroughs and tests

A **walkthrough** tests a model by hand.

1. Write a scenario from the request.
2. Write the state after every call. Use only the fields and operations in the model.
3. If you get stuck, find out why. Either the model has a gap, so change it. Or the request does not say, so decide or ask.

- Every walkthrough step becomes a unit test: a starting state (given), one operation (when), the expected state (then).
- Every clause of the specification gets at least one test. Preconditions get none.

### Scenarios

**In plain words.** A scenario is one concrete example of the requirements: the state before, one action, the state after.

| Part | Booking succeeds | Booking refused |
|---|---|---|
| **Given** | The vet has 7 visits that day. The pet has no visit at that time. | The vet has 8 visits that day. The pet has no visit at that time. |
| **When** | The owner books a visit. | The owner books a visit. |
| **Then** | The visit is added. The vet has 8 visits that day. | No visit is added. The vet still has 8 visits that day. |

- **The reader's term.** **Given** is the state before. **When** is one action by one actor. **Then** is the state after.
- **What scenarios are for.** They show requirements that are missing or unclear. They show the data the model will need.
- **Writing them well.** Use the client's words, not your design. List the same state items in the same order every time. Cover every valid starting state for each action. State what is true, not the steps that made it true.
- **A hidden assumption.** Decide it, write the decision down, and check it with the client.
- **Conflicting requirements.** Two different Thens are both valid for the same Given and When. Decide which requirement wins and confirm with the client.
- **Trap.** A Then must state everything the action changes. If it leaves something out, the old state still holds, and the same action may be allowed twice.

### Data models

**In plain words.** A data model puts the state from every scenario into one picture. It says what information exists, not how it is stored.

| Term | Plain meaning | Clinic example |
|---|---|---|
| **Entity** | A kind of thing the system keeps information about. | Pet, Vet |
| **Property** | One simple fact about each instance: a number, text, yes or no, or a time. | A pet's name |
| **Relationship** | A labelled connection between two entities. | Owner "owns" Pet |
| **Cardinality** | How many instances can be connected, written at each end. | `1`, `0..3`, `*` |
| **Rule** | A constraint the diagram cannot show. | A vet has at most 8 visits a day. |

- A cardinality is exact (`1`), a range (`0..3`) or any number (`*`).

**Problem.** The first model has one relationship: Pet "sees" Vet. The scenario says "that day" and "at that time". Nothing in the model can hold a time.

**Fix.** A relationship with state of its own becomes an entity. "Sees" becomes the entity **Visit** with the property "start time".

| Relationship | Ends | Read as |
|---|---|---|
| has | Pet `1`, Visit `*` | A pet has any number of visits. A visit is for 1 pet. |
| takes | Vet `1`, Visit `*` | A vet takes any number of visits. A visit is with 1 vet. |

- The time cannot go on Pet. A property is one fact per instance, and a pet can have many visits.

The steps for building one:

1. Collect every Given and Then line.
2. Mark the nouns that keep coming back. They become entities.
3. Sort the other phrases. A phrase about one thing is a property. A phrase that connects two things is a relationship. A phrase that follows from other facts is a derived rule.
4. Turn any relationship with its own state into an entity.
5. Put a cardinality on each end of every relationship.
6. Write what is left as rules.
7. Check that every Given and Then can be said using the model. If one cannot, the model is incomplete.

### Rules the diagram cannot show

| Kind | Template | Clinic example |
|---|---|---|
| **Derived** | A __ is __ when __. | A day is full when the vet has 8 visits. |
| **Bound** | A __ has at most (or at least) __. | A vet has at most 8 visits a day. |
| **Condition** | If __, then __. | If a visit starts in under 24 hours, then it cannot be cancelled. |

- **Store facts, not conclusions.** "Full" is not stored. It follows from the visits.
- **Use structure first.** Entities, relationships and cardinalities come first. Rules cover only what the diagram cannot show.
- **More than one model can be correct.**
- **Trap.** A data model has no operations and no preconditions. Do not answer a data-model question with lecture 16's vocabulary.

## 12. Turning a model into checkable behaviour (specification)

This section comes from [lecture 19](lectures/19-specification-validation.md).

**In plain words.** A data model says what information exists. A specification says exactly what the system does to that information. You get one from the other by taking a scenario and writing each of its lines as a check.

The examples keep the vet clinic from section 11.

### A scenario as a REST sequence

1. Each **Given** line becomes a GET that reads the state before.
2. The **When** line becomes the one request that changes something.
3. Each **Then** line becomes a GET that reads the state after.

| Scenario line | Request |
|---|---|
| Given: the vet has fewer than 8 visits that day. | `GET /visits?vet=v4&day=2026-12-01` |
| Given: the pet has no visit at that time. | `GET /visits?pet=p9&day=2026-12-01` |
| When: the owner books a visit. | `POST /visits` with the pet, the vet and the start time |
| Then: the visit exists. | `GET /visits/{id}`, using the id the POST returned |
| Then: the vet has one more visit that day. | `GET /visits?vet=v4&day=2026-12-01` |

- **How to spot it.** A scenario beside blank request lines, or "write the requests that check this scenario".
- **Trap.** Only the When line changes data. Do not write a Given or Then line as a POST or a PUT. The check would then change the state it is checking.

### Simulating a change by hand

1. Write the instances that exist before the action, with their property values.
2. Apply the action. Add, remove or change only what the Then lines say.
3. Read every rule again against the new instances. Each one must still hold.

- If a rule cannot be checked from the data in the model, the model is missing something.
- This is the walkthrough from section 11, done on a data model.

### A scenario as a TypeScript test

**In plain words.** Write the scenario as a test against your classes. If a line cannot be written, the classes are missing something.

**Problem.** The first class design has `Visit`, `Vet` and `Pet`. Nothing holds all the visits.

```ts
it("books a visit", () => {
  const vet = new Vet();
  // Given: the vet has fewer than 8 visits that day
  expect(/* ??? */).to.be.below(8);   // no class can answer this
});
```

**Fix.** Add the class that owns the collection. It can answer the question and it can do the action.

```ts
class Clinic {
  constructor(private vets: Vet[]) {}
  visitsFor(vet: Vet, day: string): Visit[] { /* ... */ }
  book(pet: Pet, vet: Vet, start: Date): void { /* ... */ }
}

it("books a visit", () => {
  const vet = new Vet();
  const pet = new Pet();
  const clinic = new Clinic([vet]);
  const start = new Date("2026-12-01T10:00");
  // Given: the vet has fewer than 8 visits that day
  expect(clinic.visitsFor(vet, "2026-12-01")).to.have.length.below(8);
  // When: the owner books a visit
  clinic.book(pet, vet, start);
  // Then: the vet has one more visit that day
  expect(clinic.visitsFor(vet, "2026-12-01")).to.have.length(1);
});
```

- **The term.** A specification can be written as a **REST sequence** or as a **test against a class diagram**. Both come from the same data model and the same scenarios.
- **How to spot it.** A test with a blank or a `???` where a Given line should be.
- **Trap.** The fix is not to delete the Given line. The line shows that no class can answer the question, so add the class or the method that can.

### Exam method: finish the scenarios, the model and the tests

The exam's modelling problem gives a list of rules and three half-finished pieces. Each has its own check.

**A scenario with blanks.**

1. For a blank Then, list everything the action changes: what moved, what was removed, every counter or score, whose turn it is, and whether something is now over or full.
2. For a blank Given, write the one fact that makes the Then true. For a refused action, it is the rule that refuses it.
3. Leave out anything the action does not touch. The question says "every detail needed, nothing extra".

**A data model with blanks.**

1. Go through the rules one line at a time. Each fact needs a property, a relationship or a rule.
2. A property is a simple value with a type, such as `score: number`.
3. "Has many" is never a list property. It is a relationship with a cardinality at each end.
4. A fact that follows from other facts is not stored.

**Tests from an interface.**

1. Build the Given with the setup object the interface offers.
2. Make the When one call.
3. Write one `expect` for each Then line, and no others.
4. For a refused action, wrap the call: `expect(() => game.move(...)).to.throw();`. Then assert that the state is unchanged.
5. Read the interface's comments for how things are numbered, such as rows from 1, and use the scenario's own numbers.

- **Trap.** A Given that the setup object cannot express has to be built with calls before the When.
- **Trap.** An assertion the scenario does not state can fail for a reason the scenario is not about.

## 13. Describing qualities such as speed and reliability (non-functional requirements)

This section comes from [lecture 20](lectures/20-non-functional-requirements.md).

### Function and quality

**In plain words.** Every feature can work and the system can still be bad. It can be slow, lose data on a restart, or break when a request is sent twice.

| Kind | It says | Clinic example |
|---|---|---|
| **Functional requirement** | What the system does. | It books a visit. |
| **Non-functional requirement (NFR)** | How well the system does it. | The booking is still there after a restart. |

- A **quality attribute** is a kind of "how well". The deck names performance, reliability, durability, security, usability, compatibility, fault tolerance, robustness and integrity.

### Making a quality checkable

**In plain words.** "It should be fast" cannot be tested. A requirement needs something to measure, a pass mark and a situation.

**Problem.** "The clinic system should be reliable and fast."

**Fix.** Give each quality three parts.

1. A **measure**: something you can observe.
2. A **threshold**: the value that separates pass from fail.
3. A **specific situation**: the scenario or test case it is checked in.

| Quality | Vague | Specific |
|---|---|---|
| Durability | Do not lose work. | A booked visit can be opened after the server restarts. |
| Fault tolerance | Handle a bad connection. | The same booking sent twice creates one visit. |
| Usability | Give helpful errors. | A malformed request gets a response that says what is wrong. |
| Performance | Be fast. | With 1,000 visits stored, the list responds in under 200 ms. |

- The client or another stakeholder chooses the threshold. The 200 ms here is made up.
- **How to spot it.** Words with no number or test behind them: fast, reliable, secure, easy to use.
- **Trap.** A quality with no threshold is not yet a requirement. Say what would be measured and what value passes.

### What the happy path assumes

**In plain words.** A normal scenario quietly assumes that nothing unusual happens. Each assumption you break gives one non-functional scenario.

| The scenario assumes the request is | Quality tested when that is false |
|---|---|
| Sent once. | Fault tolerance |
| Well-formed. | Robustness |
| A normal size. | Performance |
| Finished before anything goes wrong. | Durability |
| The only request at that moment. | Integrity |
| From someone allowed to make it. | Security |
| From the current version of the client. | Compatibility |

**Steps.**

1. Write the normal scenario.
2. List what it assumes.
3. Break one assumption and put it into the When line.
4. Write the Then line the client wants in that case. This scenario is the NFR.
5. Write it as a test, which makes it exact.

```ts
it("a booked visit survives a restart", async () => {
  const folder = await emptyFolder();
  const before = startApp(folder);
  const made = await request(before).post("/visits").send(VISIT);
  const after = startApp(folder);   // a new server, same folder
  const res = await request(after).get(`/visits/${made.body.id}`);
  expect(res.status).to.equal(200);
});
```

- **How to spot it.** "What does this scenario assume?" or "write a scenario for durability".
- **Trap.** "Sent twice creates one" fails for a plain POST, because each POST creates a new thing. Section 10 has the fix: the client picks the id and sends a PUT.

### Qualities pull against each other

| Tension | Why |
|---|---|
| Security and usability | More checks mean more steps for the user. |
| Performance and security | Encryption and permission checks add work to every request. |
| Durability and privacy | Keep everything, or delete personal data once it is not needed. |
| Performance and fairness | A fast scheduler that serves the first request gives the best slots to whoever asks first. |

- Vague requirements rarely conflict. "Fast" and "do not lose work" both sound fine.
- The conflict shows up when the requirements become specific.
- Stakeholders stay involved. They choose the thresholds and they say which requirement wins.

## 14. Choosing a design to meet those qualities (architecture)

This section comes from [lecture 21](lectures/21-architecture.md).

**In plain words.** A non-functional requirement is a reason to shape the design a certain way. You have seen this already: testability led to passing dependencies in, and extensibility led to refactoring and patterns.

### Two views of a design

| View | Made of | Plain meaning |
|---|---|---|
| **Static view** | **Modules** joined by **dependencies** | A module is a unit of code: a file, a class or a namespace. A dependency is one module using another, such as an import or a call. |
| **Dynamic view** | **Components** joined by **connectors** | A component is a piece of the running system. It has one responsibility and its own state, and it is used only through its interface. A connector is how two components interact while running: a call, a read or a write. |

- In a dynamic diagram the boxes are components and the arrows are connectors. The arrows trace the path of one request, such as client, routes, scheduler, store.
- **Trap.** Do not mix the views. An import is a dependency in the static view. A call that happens while the system runs is a connector in the dynamic view.

### A cache: performance against durability

**In plain words.** Reading the disk on every request is slow. Keeping a copy in memory is fast, but the copy has to stay equal to the disk.

- The performance requirement: `GET /visits` responds in under 10 ms.
- The durability requirement: a visit that was saved shows up afterwards.

**Problem.**

```ts
class DiskStore implements VisitStore {
  all(): Visit[] { return readEveryVisitFromDisk(); }   // every GET
  save(v: Visit): void { writeToDisk(v); }
}
```

**Fix.** Visits are read far more often than they change. So read the disk once, and read it again only after a change.

```ts
class CachedStore implements VisitStore {
  private copy: Visit[] | undefined;
  constructor(private disk: VisitStore) {}
  all(): Visit[] {
    if (!this.copy) this.copy = this.disk.all();   // disk only when needed
    return this.copy;
  }
  save(v: Visit): void {
    this.disk.save(v);        // the disk stays the real record
    this.copy = undefined;    // the copy is now out of date
  }
}
```

- **The term.** A **cache** is a stored copy that saves repeating slow work.
- **How to spot it.** A latency requirement on a read, plus data that is read much more often than it is written.
- **Trap.** "Add a cache" alone is half an answer. Say when the copy is refreshed. A copy that is not refreshed after a write breaks the durability requirement.
- `CachedStore` has the shape of the Decorator in section 7: the same interface, holding one object of that interface.

### Work that does not fit in one request

**In plain words.** Some work takes minutes. The client's connection gives up before the answer is ready, and a client that tries again starts the work again.

**Steps for the fix.**

1. Answer straight away with **202 Accepted** and an id.
2. Do the work in the background.
3. Keep a list of the ids that are still being worked on.
4. The client sends a GET for that id to ask whether it is done.

| Test | Before the change | After the change |
|---|---|---|
| A huge job | Fails. The request times out. | Passes. |
| A restart in the middle | Passes. | Fails. The list of pending ids was in memory and is lost. |

- Building for performance had a side effect on durability. The cause was the decision about where the pending state lives.
- **How to spot it.** A request that does long work before it answers. Timeouts. Retries that start the same job twice.
- **Trap.** State kept only in memory is lost on a restart. When a design adds a list, a set or a cache in memory, ask what a restart does to it.

### What to say about a trade-off

- The first fix you think of usually trades one quality for another.
- Better options often change when or where the work happens: earlier, less often, or closer to the user.
- Whether two qualities conflict depends on the designs you have thought of. Look for another option before saying it cannot be done.
- Some qualities help each other. Faster responses also make the system easier to use.
- When two qualities do conflict, the stakeholder decides. Your job is to say clearly what each option gives up.
- **Trap.** The 202 design's pending list lost on a restart has no fix in the deck. A good answer moves that state to disk before answering 202 and restarts pending jobs on start-up, then says it makes the answer slower.

## 15. How teams organize software work (software process)

This section comes from the reader's Process chapter, because [lecture 22](lectures/22-modern-software-collaboration-ai.md) never got a deck of its own. Study it last. The reason is under The last two lectures, at the end of this page.

**In plain words.** A process says who does what and when. It keeps every stakeholder aware of what is asked of them.

### Waterfall and spiral

| Process | How it runs | Weakness |
|---|---|---|
| **Waterfall** | One phase after another. Each phase needs sign-off before the next starts. | Going back is resisted, so requirements are fixed early. Nothing can be checked until the end. |
| **Spiral** | Repeats planning, risk analysis, engineering and evaluation on every turn. | Risk analysis is heavy, and a turn often takes over a year, so feedback is slow. |

- **Trap.** A client who does not know what they want yet is the case against waterfall.

### Agile

- The manifesto prefers four things.
    1. Individuals and interactions over processes and tools.
    2. Working software over comprehensive documentation.
    3. Customer collaboration over contract negotiation.
    4. Responding to change over following a plan.
- **XP** keeps the system always buildable. Its five principles are communication, simplicity, feedback, courage and respect.
- **TDD** has four steps: add a test, see it fail, write just enough code to pass, refactor. Lecture 5 calls it red, green, refactor.

### Scrum and Kanban

| | Scrum | Kanban |
|---|---|---|
| Rhythm | Fixed sprints of one to three weeks. | Continuous flow, no sprints. |
| Ships | At the end of each sprint. | As soon as an item reaches done. |
| Controls work by | The sprint backlog chosen at planning. | WiP limits on the doing and review columns. |

- Scrum roles: the **product owner** ranks features, the **scrum lead** runs the process and clears blockers, and the **team** is 5 to 9 people.
- Scrum meetings: sprint planning, a daily standup, the sprint review and the retrospective.
- The **product backlog** is everything left to build. The **sprint backlog** is what this sprint will build.
- **Trap.** The scrum lead is not the team's manager.

## Look-alikes

### Coupling, cohesion, connascence, binding

| Term | It is about | You want |
|---|---|---|
| **Coupling** | The ties between units. | Low, never zero. |
| **Cohesion** | How well the code inside one unit belongs together. | High. |
| **Connascence** | The strength of one coupling tie. | Weak: Name or Type. |
| **Binding** | What two lines inside one unit share: data, logic or order. | Lines with shared bindings kept together. |

### Stand-ins used in tests

| Word | What it is | Helps |
|---|---|---|
| **Test double** | The deck's general word for any stand-in for a dependency. | |
| **Stub** | Controls what the dependency gives back. | Controllability |
| **Spy** | Records what the code under test sent out. | Observability |
| **Fake** | The reader's general word for a stand-in a developer writes. | Either |
| **Mock** | Not defined in the lectures. It appears only in the reader's links. Answer with stub or spy. | |

### The four patterns, by what the class holds

| Pattern | The class implements the interface and holds | What changes |
|---|---|---|
| **Adapter** | One object of a different class. | The interface changes. The behaviour stays. |
| **Decorator** | One object of the same interface. | The interface stays. The behaviour changes. |
| **Composite** | An array of the same interface. | The interface stays. One call goes to every child in a tree. |
| **State** | One state object, plus `setState`. | The held object is swapped at run time. |

### Two things called an adapter

| Where | Who owns the interface | Whose terms it is written in |
|---|---|---|
| The Adapter pattern, lecture 8 | The client's side of a foreign library. | The client's. |
| Ports and adapters, lecture 11 | The core. It is called a port. | The core's. |

### Words that mean different things in two places

| Word or pair | One meaning | The other meaning |
|---|---|---|
| Precondition | In partitioning it narrows the inputs, and invalid classes are tested. | In a specification it is the caller's job and is never tested. |
| Given, when, then | A scenario, written from the request in the client's words. | A walkthrough step or a unit test, which traces a model or checks code. |
| Model | Lecture 16: classes, fields, operations and four kinds of rule. | Lecture 18: entities, properties, relationships and three kinds of rule. |
| Partitioning and coverage | Partitioning picks tests from the spec. It is black-box. | Coverage measures what code ran. It is glass-box. |
| Smell and connascence | Magic value and duplicate code are smells. | The same code is connascence of value and of algorithm. |
| MINOR and PATCH | MINOR adds something the client may choose to use. | PATCH improves behaviour and the client changes nothing. |
| OCP and API design | OCP: new behaviour goes in a new class. | API design: the insides change freely and the surface rarely. |
| REST and API design | REST is judged by the four constraints. | Any API is judged by the four principles and by change severity. |
| Test levels | Lecture 11 asks which level should catch a given bug. | Lecture 12 asks what each level costs and how many of each to write. |
| Scenario and NFR scenario | A scenario says what the system does in one situation. | An NFR scenario puts a broken assumption, such as a restart, into the When to test how well it does it. |
| Static and dynamic view | Static: modules joined by dependencies, such as imports. | Dynamic: running components joined by connectors, such as a call at run time. |

## The last two lectures

### Lecture 22 (Tue Dec 1), Modern Software Collaboration and AI

- No deck was ever posted for this lecture. Checked on Dec 15: its link still serves the lecture 21 deck.
- So nothing on this page comes from what was taught that day. Section 15 is the reader's Process chapter, which is the closest match.
- It is the least likely section to be tested. There are three reasons.
    1. The course review deck lists every topic of the term, and process is not on the list.
    2. No post on Piazza mentions waterfall, Scrum or any other process.
    3. The instructors say the final has the same kinds of problem as the midterm: reading code, writing code, diagrams and models. Process fits none of them.
    4. The instructors' practice final has no process question.
- It is still course material, so read section 15 once and put the Scrum and Kanban table on the cheat sheet. Do not spend more than 20 minutes on it.

### Lecture 23 (Thu Dec 3), Course Review

- This lecture had no new material. It gave the exam logistics at the top of this page, the study tips below, and one summary of the term.
- The summary: the course asked one question all term, **what makes the next change cheap?** It asked it at five sizes.

| Size | The question | Topics | Sections here |
|---|---|---|---|
| Classes | Can I change one part of my code without breaking another part? | Coupling, cohesion, refactoring | 1 to 3 |
| Seams | Can I check my change without the rest of the system? | Testability, test doubles, DIP and LSP, strong tests and partitioning | 4 to 6 |
| Modules | Can new variation be added without editing existing code? | Design patterns, boundaries | 7 and 8 |
| Contracts | Can I change my side without breaking your side? | API design, versioning, REST | 9 and 10 |
| Systems | Are we building the right thing, and will it hold up when deployed? | Scenarios, data models, specifications, non-functional requirements, architecture | 11 to 14 |

- Use the table on an open-ended design question. Say which size the problem is at, then answer that row's question with that row's terms.
- **Trap.** A design question can sit at two sizes. A slow route is a systems problem (performance), and its fix can be a contracts change (a new status code). Name both.

### The deck's study tips

1. Focus on the topics the midterm did not cover, and on the ones you are unsure about.
2. Redo the activities in the `lecture_code` repository. Look at the answers only after trying.
3. Redo the labs.
4. Write the cheat sheet. The deck says its value is the review, not the reference.
5. Print the practice final (Piazza @364), time it, then mark it with the posted solutions.
6. Make up one exam-style question of your own.
