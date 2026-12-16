# CPSC 310 — Practice final 2

- This is a second practice final, written to the same layout as the instructors' practice final on Piazza @364.
- It has four problems worth 100 points. You have 150 minutes.
- It tests the topics that the instructors' practice final leaves out, so the two together cover the course.
- Do the instructors' practice final first. Do this one after it.
- Print this page or keep it on one screen, and write your answers on paper. Close every other tab.
- You may use your handwritten cheat sheet.
- The [solutions](11-practice-final-2-solutions.md) are on a separate page. Open them only when the 150 minutes are over.
- All the code here is new. None of it comes from the course.

## Question types and marks

- **True or false.** Pick one. A right answer is +1, a wrong answer is -0.25, a blank is 0.
- **Multiple choice.** Pick one. A right answer earns the mark. A wrong answer or a blank earns 0.
- **Multiple answer.** Pick every option that applies. Each right pick is +0.5 and each wrong pick is -0.25.
- **Justification.** Write one or two sentences. Be exact and point at specific lines.
- **Code.** Write valid TypeScript. Pseudocode earns nothing. Most answers need under 10 lines.

| Problem | Topic | Points | Suggested time |
|---|---|---:|---:|
| 1 | Testability and test doubles | 15 | 20 min |
| 2 | API design, change severity and REST | 25 | 32 min |
| 3 | Design patterns: State and Decorator | 30 | 39 min |
| 4 | Modelling, specification and qualities | 30 | 39 min |

That leaves 20 minutes to check your work.

## Problem 1 (15 points): Testability and test doubles

A greenhouse waters its plants with this code.

```text
 1  class SoilSensor {
 2    /** Reads the real probe. Returns 0 (dry) to 100 (soaked). */
 3    moisture(): number { /* talks to hardware */ }
 4  }
 5  class Sprinkler {
 6    /** Opens the real valve for the given number of minutes. */
 7    open(minutes: number): void { /* talks to hardware */ }
 8  }
 9
10  class Waterer {
11    private lastRun = "never";
12
13    /** Waters for 15 minutes when it is morning (06:00 to 09:59)
14     *  and the soil moisture is below 30. Otherwise does nothing. */
15    check(): void {
16      const hour = new Date().getHours();
17      const level = new SoilSensor().moisture();
18      if (hour >= 6 && hour < 10 && level < 30) {
19        new Sprinkler().open(15);
20        this.lastRun = "watered";
21      } else {
22        this.lastRun = "skipped";
23      }
24    }
25  }
```

Five facts about `check()`:

- A. It reads the clock itself (line 16).
- B. It builds its own `SoilSensor` (line 17).
- C. It builds its own `Sprinkler`, and nothing reports that the valve opened (line 19).
- D. `lastRun` is private and no method returns it (lines 11, 20 and 22).
- E. It returns `void`.

### 1(a) Controllability (2 points, multiple answer)

Which of A to E lower the **controllability** of `check()`?

### 1(b) Observability (2 points, multiple answer)

Which of A to E lower the **observability** of `check()`?

### 1(c) True or false (3 points)

1. Making `lastRun` public is the best way to let a test check what `check()` did.
2. A stub mainly helps controllability, and a spy mainly helps observability.
3. If the refactored `Waterer` compiles when it is given a test double, the double is a valid substitute for the real class.

### 1(d) Refactor (4 points, code)

Refactor `Waterer` so a test can choose the hour and the moisture and can see whether the valve opened. Use these three interfaces. Write the constructor and `check()`.

```ts
interface Clock { hour(): number; }
interface Moisture { moisture(): number; }
interface Valve { open(minutes: number): void; }
```

### 1(e) Test (2 points, code)

Write one mocha test named "waters on a dry morning" for your refactored `Waterer`. Use a stub for the clock and the moisture, and a spy for the valve. Label which object is which.

### 1(f) Substitution (2 points)

A teammate adds this class and passes it to `Waterer` as the valve.

```ts
class GentleSprinkler extends Sprinkler {
  open(minutes: number): void {
    if (minutes > 10) throw new Error("too long");
    super.open(minutes);
  }
}
```

1. Pick one (1 point):
    - A. Fine. The child weakens the precondition.
    - B. Violation. The child strengthens the precondition.
    - C. Violation. The child weakens the postcondition.
    - D. Fine. The child strengthens the postcondition.
2. Justify your answer by pointing at one line of `Waterer` (1 point).

## Problem 2 (25 points): API design, change severity and REST

A library lets members place holds on books. This class is published as version 3.2.5 and many clients use it.

```text
 1  class HoldDesk {
 2    public queue: string[] = [];     // member ids; index 0 is next
 3
 4    /** Call tidy() before nextUp(). */
 5    nextUp(): string { return this.queue[0]; }
 6
 7    tidy(): void { /* removes expired holds */ }
 8
 9    /** Adds the member to the end of the queue, once. */
10    place(memberId: string, bookId: string): void { /* ... */ }
11
12    /** kind is "email" or "text". */
13    setNotice(kind: string): void { /* ... */ }
14  }
```

### 2(a) Design principles (4 points, multiple choice)

For each item, pick the one principle it most clearly breaks: **information hiding**, **obliviousness**, **easy to use and hard to misuse**, or **contract completeness**.

1. Line 2.
2. The comment on line 4.
3. Line 13.
4. Nothing says what `nextUp()` returns when the queue is empty.

### 2(b) Change severity (6 points)

Label each change MAJOR, MINOR, PATCH or NONE. Assume no client relies on a bug.

1. `place` is renamed to `placeHold`.
2. `place` gains an optional third parameter, `pickupBranch?: string`.
3. The private code inside `tidy()` is split into two private methods. Its behaviour and speed do not change.
4. `place()` used to add a member twice when it was called twice. It now adds the member once, as its comment always said.
5. The return type of `nextUp()` changes from `string` to `string | undefined`.
6. One release contains changes 2, 3 and 4 only. What is the new version number?

### 2(c) A safe change (3 points, code)

The team needs `place` to take a pickup branch, and the new code must always have a value for it. Write the new signature of `place` so that the change is MINOR. Then say in one sentence why existing callers are not affected.

### 2(d) REST

The library also publishes this REST API.

```text
// Lists a member's holds, two at a time. This returns the first two.
GET /members/:memberId/holds
  → 200 [ { "book": "b17", "position": 3 }, { "book": "b40", "position": 1 } ]

// Returns the two holds after the ones this client was last sent.
GET /members/:memberId/holds/next
  → 200 [ { "book": "b52", "position": 6 } ]

// Places a hold. The server adds the member to the end of the book's queue.
POST /placeHold?member=m4&book=b17
  → 201 { "position": 3 }

// Cancels a member's hold on a book.
DELETE /books/:bookId/holds/:memberId
  → 204
  → 404 if the member has no hold on the book
```

#### 2(d)(i) Statelessness (4 points)

Does this API break statelessness? If it does, give a sequence of requests that shows it, and rewrite the route that causes it. If it does not, justify why.

#### 2(d)(ii) Placing a hold (4 points)

1. Name two different REST problems with `POST /placeHold?member=m4&book=b17`.
2. Give a sequence of requests that shows one of them causing wrong data.
3. Rewrite the route so that both problems are gone, and say why a resend is now safe.

#### 2(d)(iii) Short answers (4 points)

1. True or false: the DELETE route is not idempotent, because the second identical request returns 404 instead of 204.
2. True or false: `GET /members/:memberId/holds` follows connectedness as it is listed.
3. Multiple choice: a request body is `{"pickupBranch": 7}`, and a branch must be a text name. Which status fits best: 400, 404, 422 or 500?
4. Multiple choice: a request body is cut off in the middle, as `{"pickupBranch": `. Which status fits best: 400, 404, 422 or 500?

## Problem 3 (30 points): Design patterns

A news site tracks each article's status with this class.

```text
 1  class Article {
 2    private status: "draft" | "review" | "published" = "draft";
 3
 4    submit(): void {
 5      if (this.status === "draft") this.status = "review";
 6      else throw new Error("cannot submit");
 7    }
 8
 9    approve(): void {
10      if (this.status === "review") this.status = "published";
11      else throw new Error("cannot approve");
12    }
13
14    reject(): void {
15      if (this.status === "review") this.status = "draft";
16      else throw new Error("cannot reject");
17    }
18
19    label(): string {
20      if (this.status === "draft") return "Draft";
21      else if (this.status === "review") return "In review";
22      else return "Published";
23    }
24  }
```

A feature request comes in for a **legal check**. It is a new status, `"legal"`, with these rules.

- Approving an article in review now moves it to the legal check, not to published.
- Approving an article in the legal check publishes it.
- Rejecting an article in the legal check moves it back to draft.
- Submitting an article in the legal check is an error.
- Its label is "Legal check".

### 3(a) Pre-analysis (5 points)

Suppose you add the feature directly to the code above.

1. List the changes `Article` needs. Give line numbers (3 points).
2. One of these changes, if you forget it, still compiles and gives a wrong answer with no error. Which one, and why (1 point)?
3. Name the two kinds of pain this change shows, with one sentence each (1 point).

### 3(b) Refactoring (12 points, code)

A developer refactors `Article` with the State pattern and introduces this interface.

```ts
interface ArticleState {
  submit(a: Article): void;
  approve(a: Article): void;
  reject(a: Article): void;
  label(): string;
}
```

1. Write the refactored `Article`, as it is before the feature. It must not check which state it is in. An article starts as a draft, and the class for that state is named `Draft` (4 points).
2. Write the class `Review`, as it is before the feature. The class for the published state is named `Published` (4 points).
3. Now add the feature. Write the class `Legal`. Then list every line of the existing refactored code that must change (4 points).

### 3(c) Post-analysis (5 points)

A second feature is requested: an `archive()` event, which moves an article in any status to a new status, "archived".

1. In the original code with the legal check added, how many classes must be edited (1 point)?
2. In the refactored code with the legal check added, which of these must be edited? Multiple answer (2 points): `ArticleState`, `Article`, `Draft`, `Review`, `Legal`, `Published`.
3. True or false: the State pattern made a new status cheap and a new event expensive (1 point).
4. True or false: after the refactoring, `setState` can be private (1 point).

### 3(d) A second pattern (8 points)

The site shows an article through this interface.

```ts
interface Renderer { render(text: string): string; }

class PlainRenderer implements Renderer {
  render(text: string): string { return text; }
}
```

Editors want three optional extras: a copyright footer, a "Sponsored" banner and a word count. An editor picks any combination for each article while the site is running. A teammate proposes one subclass of `PlainRenderer` for every combination.

1. How many subclasses does the teammate's plan need to cover every combination of one or more extras (1 point)?
2. Multiple choice: which pattern fits, Adapter, Composite, Decorator or State (1 point)?
3. Justify your choice by saying what each new class implements and what it holds (2 points).
4. Write the class `WithFooter`. It adds `"\n(c) Daily Owl"` after the text (3 points, code).
5. The class below also exists. What does each of the two expressions return, and which cost of the pattern does this show (1 point)?

```ts
class WithWordCount implements Renderer {
  constructor(private inner: Renderer) {}
  render(text: string): string {
    const out = this.inner.render(text);
    return out + "\nWords: " + out.split(/\s+/).length;
  }
}

new WithFooter(new WithWordCount(new PlainRenderer())).render("Hi there");
new WithWordCount(new WithFooter(new PlainRenderer())).render("Hi there");
```

## Problem 4 (30 points): Modelling, specification and qualities

A city asks you to build **BikeShare**. These are the requirements.

- The system has stations. Each station has a name and a fixed, positive number of docks. The docks are numbered from 1.
- A dock holds at most one bike. Every bike has an id.
- A member has a balance, which is the money the member owes. It starts at $0.
- A member can have at most one bike out at a time.
- A member unlocks a bike by naming a station and a dock that holds a bike. The bike leaves the dock and a trip starts.
- A member whose balance is $10 or more cannot unlock a bike.
- A member returns a bike by naming a station and an empty dock. The bike goes into that dock and the trip ends.
- A trip of 30 minutes or less is free. A longer trip adds $2 to the member's balance.

### 4(a) Scenarios (8 points)

A teammate started these scenarios. Fill in each blank. Include every detail that is needed and nothing extra.

**Scenario (i)** (3 points)

- Given:
    - Member M has no bike out.
    - M's balance is $0.
    - Dock 3 at station A holds bike B7.
- When:
    - M unlocks the bike in dock 3 at station A.
- Then:
    - ________
    - ________

**Scenario (ii)** (2 points)

- Given:
    - Member M has no bike out.
    - ________
    - Dock 3 at station A holds bike B7.
- When:
    - M tries to unlock the bike in dock 3 at station A.
- Then:
    - M has no bike out.
    - Dock 3 at station A still holds bike B7.

**Scenario (iii)** (3 points)

- Given:
    - Member M has bike B7 out, on a trip that started 40 minutes ago.
    - M's balance is $9.
    - Dock 5 at station B is empty.
- When:
    - M returns the bike to dock 5 at station B.
- Then:
    - M's balance is $____.
    - ________
    - ________

### 4(b) Data model (7 points)

The teammate also started the data model.

| Entity | Properties so far |
|---|---|
| Station | `name: string` |
| Dock | `number: number` |
| Bike | `id: string` |
| Member | ________ |
| Trip | ________ |

| Relationship | First end | Second end |
|---|---|---|
| Station "has" Dock | Station: `1` | Dock: ____ |
| Dock "holds" Bike | Dock: ____ | Bike: ____ |
| Member "takes" Trip | Member: `1` | Trip: ____ |
| Trip "uses" Bike | Trip: `*` | Bike: ____ |

1. Fill in the properties of Member and Trip, with a type for each (2 points).
2. Fill in the five missing cardinalities (2 points).
3. Write one **bound** rule and one **condition** rule from the requirements that the tables cannot show (2 points).
4. The teammate wants to add `bikes: Bike[]` to Station. Say in one sentence what is wrong with that (1 point).

### 4(c) Specification and tests (7 points, code)

This is the TypeScript interface for BikeShare.

```ts
interface DockRef { station: string; dock: number; }

/** A starting state, for use in tests. */
interface Setup {
  /** Docks that hold a bike. Every other dock starts empty. */
  bikes: { at: DockRef; bike: string }[];
  /** What each member owes. A member who is not listed owes 0. */
  balances: { member: string; owes: number }[];
}

interface BikeShare {
  /** @returns the id of the bike in the dock, or undefined when it is empty */
  bikeAt(at: DockRef): string | undefined;

  /** @returns the id of the bike the member has out, or undefined */
  bikeOutFor(member: string): string | undefined;

  /** @returns the amount the member owes, in dollars */
  balance(member: string): number;

  /**
   * Starts a trip at the time `now`.
   * @throws Error if the dock is empty, or the member already has
   *         a bike out, or the member owes 10 or more.
   * @post The dock is empty and the member has that bike out.
   */
  unlock(member: string, at: DockRef, now: Date): void;

  /**
   * Ends the member's trip at the time `now`.
   * @throws Error if the member has no bike out, or the dock is not empty.
   * @post The dock holds the bike and the member has no bike out.
   *       If the trip lasted more than 30 minutes, the member owes 2 more.
   */
  giveBack(member: string, at: DockRef, now: Date): void;
}

/** Creates a system with the given stations. */
declare function newBikeShare(
  stations: { name: string; docks: number }[],
  setup?: Setup,
): BikeShare;
```

Write mocha tests with chai's `expect` for the three scenarios in 4(a). Station A has 4 docks and station B has 6. Assert only what each scenario states.

1. Scenario (i) (2 points).
2. Scenario (ii) (2 points).
3. Scenario (iii) (3 points). Notice that `Setup` cannot start a trip.

### 4(d) Qualities and design (8 points)

1. A stakeholder writes "Unlocking should be fast." Rewrite it as a requirement that can be checked. Label its measure, its threshold and its situation (2 points).
2. Scenario (i) assumes the unlock request is sent once. Break that assumption. Write the Given, When and Then of the new scenario, and name the quality it tests (2 points).
3. Today every read of a balance reads a file on disk, which takes about 40 ms. To make it faster, the team changes the design: every member's balance is kept only in a `Map` in memory and nothing is written to disk (3 points).
    - Say whether each of these two tests passes or fails, before and after the change: "a balance is returned in under 10 ms" and "a balance is still there after a restart".
    - Name the quality the change harms.
    - Describe a design that passes both tests, and give one cost of it.
4. True or false: when the routes module imports the store module, that import is a connector (1 point).
