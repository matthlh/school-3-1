# CPSC 310 — Practice final 2: solutions

- These are the solutions to [practice final 2](10-practice-final-2.md). Do not read them before you finish it.
- They are sample solutions. Other answers can earn full marks when they do the same job.
- Every code answer here was compiled, and every test was run and passed.
- Mark each part, add up the four problems, and send me the parts you lost marks on. I will write more questions on those.
- Each problem ends with the section of the [final review](09-final-review.md) to read if it went badly.

## Problem 1: Testability and test doubles

### 1(a) Controllability

**A and B.**

- Controllability is about what goes in. The clock and the sensor are inputs that `check()` fetches itself, so a test cannot choose them.
- C, D and E are about what comes out.

### 1(b) Observability

**C, D and E.**

- The valve opening is an effect on hardware that nothing reports.
- `lastRun` records the outcome, but it is private and no method returns it.
- A `void` return gives the test nothing to compare.

### 1(c) True or false

1. **False.** Exposing the field breaks information hiding. Add a read-only query, or pass the valve in and watch it with a spy.
2. **True.** A stub sets what the dependency gives back. A spy records what the code sent out.
3. **False.** The compiler checks the shape, not the contract. A double must also keep the interface's promises, which is the Liskov substitution principle.

### 1(d) Refactor

```ts
class Waterer {
  constructor(
    private clock: Clock,
    private soil: Moisture,
    private valve: Valve,
  ) {}

  check(): void {
    const hour = this.clock.hour();
    const level = this.soil.moisture();
    if (hour >= 6 && hour < 10 && level < 30) {
      this.valve.open(15);
    }
  }
}
```

- The marks are for three things: the dependencies come in through the constructor, they are typed as the interfaces, and `check()` contains no `new`.
- This is the dependency inversion principle. `Waterer` depends on abstractions.
- `lastRun` can go. The spy on the valve now shows what happened.
- The real program passes real objects in. Classes that wrap `Date`, `SoilSensor` and `Sprinkler` implement the three interfaces.

### 1(e) Test

```ts
class SpyValve implements Valve {
  opened: number[] = [];
  open(minutes: number): void { this.opened.push(minutes); }
}

it("waters on a dry morning", () => {
  const seven: Clock = { hour: () => 7 };          // stub
  const dry: Moisture = { moisture: () => 20 };    // stub
  const valve = new SpyValve();                    // spy
  new Waterer(seven, dry, valve).check();
  expect(valve.opened).to.deep.equal([15]);
});
```

- Any hour from 6 to 9 and any moisture below 30 is fine.
- The assertion must check the valve. A test with no assertion earns nothing.

### 1(f) Substitution

1. **B.** The child strengthens the precondition.
2. The parent accepts any number of minutes. Line 19 calls `open(15)`, which worked with a `Sprinkler` and now throws with a `GentleSprinkler`.

**If this went badly:** read sections 4 and 5 of the final review.

## Problem 2: API design, change severity and REST

### 2(a) Design principles

1. **Information hiding.** `queue` is inside state that any caller can change.
2. **Obliviousness.** The caller must know how the inside works (that expired holds linger) to use `nextUp()` correctly.
3. **Easy to use and hard to misuse.** `kind: string` accepts any text. The type `"email" | "text"` would stop a wrong call.
4. **Contract completeness.** The signature and the comment do not say what can go wrong.

### 2(b) Change severity

1. **MAJOR.** Clients must change their code.
2. **MINOR.** Clients change nothing, and there is something new they may use.
3. **NONE.** Clients cannot tell.
4. **PATCH.** Clients change nothing, and the behaviour got better. It would be MAJOR if clients relied on the bug.
5. **MAJOR.** A changed type. Code such as `const next: string = desk.nextUp()` stops compiling.
6. **3.3.0.** The most severe change in the release is MINOR. Bump the middle number and reset the last one.

### 2(c) A safe change

```ts
place(memberId: string, bookId: string, pickupBranch = "main"): void
```

- Old calls such as `place("m4", "b17")` still compile and still run, because the new parameter has a default. The new code always has a value.
- `pickupBranch?: string` earns part marks only. The question says the new code must always have a value, and an optional parameter can be `undefined`.

### 2(d)(i) Statelessness

**Yes, it breaks statelessness.**

```text
GET /members/m4/holds        → the first two holds
GET /members/m4/holds/next   → the third hold
GET /members/m4/holds/next   → something else, or nothing
```

- The same request gives different answers, because the answer depends on what the server remembers about this client's earlier requests.
- A different server, or the same server after a restart, could not answer `/next` at all.
- The fix puts the position in the request: `GET /members/m4/holds?from=2`.

### 2(d)(ii) Placing a hold

1. The two problems:
    - **Uniform interface.** The path names an action, `placeHold`, not a thing. The data is in the query of a POST.
    - **Idempotency.** A POST that is sent again adds the member again.
2. A sequence that shows wrong data:

```text
POST /placeHold?member=m4&book=b17   → 201 { "position": 3 }
POST /placeHold?member=m4&book=b17   → 201 { "position": 4 }
```

Member m4 is now in the queue for b17 twice.

3. The rewrite:

```text
PUT /books/b17/holds/m4
  → 201 { "position": 3 }   the first time
  → 200 { "position": 3 }   on a resend
```

- The hold is now a thing with its own address.
- The client picks the address, from the book id and the member id. A resend stores the same hold at the same address, so the state is the same after one request or after two.
- This address also matches the DELETE route.

### 2(d)(iii) Short answers

1. **False.** Idempotency is about the state on the server. After one DELETE or two, the hold is gone. The response may differ.
2. **False.** The response holds bare book ids and no links. To cancel a hold, the client has to build `/books/b17/holds/m4` itself.
3. **422.** The body was read, and its contents break a rule.
4. **400.** The body could not be read at all.

**If this went badly:** read sections 9 and 10 of the final review.

## Problem 3: Design patterns

### 3(a) Pre-analysis

1. The changes:
    - Line 2: add `"legal"` to the union type.
    - Line 10: an article in review now moves to `"legal"`.
    - After line 10: a new branch in `approve()`. A legal article moves to `"published"`.
    - After line 15: a new branch in `reject()`. A legal article moves to `"draft"`.
    - Before line 22: a new branch in `label()` that returns "Legal check".
    - `submit()` needs no change. Line 6 already throws for a legal article.
2. The new branch in `label()`. Without it, line 22's `else` labels a legal article "Published". That compiles and runs with no error. The other missed branches at least throw.
3. The two kinds of pain:
    - **Scatter.** One decision, what a legal article does, is edited in three methods and in the type. This is a coupling problem.
    - **Tangle.** Each method mixes the rules of every status, so the edit sits among code for other statuses. This is a cohesion problem.

### 3(b) Refactoring

Part 1, the context:

```ts
class Article {
  private state: ArticleState = new Draft();

  setState(s: ArticleState): void { this.state = s; }

  submit(): void { this.state.submit(this); }
  approve(): void { this.state.approve(this); }
  reject(): void { this.state.reject(this); }
  label(): string { return this.state.label(); }
}
```

- The marks are for holding one state, having `setState`, forwarding every event with `this`, and having no `if`.

Part 2, one state before the feature:

```ts
class Review implements ArticleState {
  submit(a: Article): void { throw new Error("cannot submit"); }
  approve(a: Article): void { a.setState(new Published()); }
  reject(a: Article): void { a.setState(new Draft()); }
  label(): string { return "In review"; }
}
```

Part 3, the feature:

```ts
class Legal implements ArticleState {
  submit(a: Article): void { throw new Error("cannot submit"); }
  approve(a: Article): void { a.setState(new Published()); }
  reject(a: Article): void { a.setState(new Draft()); }
  label(): string { return "Legal check"; }
}
```

- One existing line changes. `Review.approve` becomes `a.setState(new Legal());`.
- `Article`, `Draft` and `Published` do not change.

### 3(c) Post-analysis

1. **One.** `Article` is the only class.
2. **All six.** `ArticleState` gets the new method. `Article` forwards it. Each of the four state classes implements it. A new class, `Archived`, is also added.
3. **True.** A new status is one new class and one changed line. A new event touches the interface, the context and every state.
4. **False.** The state classes call `a.setState(...)`, so it must be public. This is one of the pattern's costs.

### 3(d) A second pattern

1. **Seven.** Three single extras, three pairs and one with all three. A fourth extra would make it fifteen.
2. **Decorator.**
3. Each extra is a class that implements `Renderer` and holds one `Renderer`. It calls the one it holds and changes the answer. Extras can then be stacked in any combination while the program runs.
4. The class:

```ts
class WithFooter implements Renderer {
  constructor(private inner: Renderer) {}
  render(text: string): string {
    return this.inner.render(text) + "\n(c) Daily Owl";
  }
}
```

5. The two results:
    - The first returns `"Hi there\nWords: 2\n(c) Daily Owl"`.
    - The second returns `"Hi there\n(c) Daily Owl\nWords: 5"`.
    - The cost: the order of the wrappers changes the result, and nothing in the types enforces an order.

**If this went badly:** read section 7 of the final review, mainly State, Decorator and the Open/Closed table.

## Problem 4: Modelling, specification and qualities

### 4(a) Scenarios

**Scenario (i).** Then:

- M has bike B7 out.
- Dock 3 at station A is empty.

"M's balance is still $0" is true but not needed. The action does not change it.

**Scenario (ii).** The missing Given line:

- M's balance is $10.

Any amount of $10 or more is right. $10 is the best choice because it is the boundary.

**Scenario (iii).** Then:

- M's balance is $11.
- M has no bike out.
- Dock 5 at station B holds bike B7.

A Then must list everything the action changes. Leaving out "M has no bike out" would let M return the same bike twice.

### 4(b) Data model

1. Properties:
    - Member: `balance: number`.
    - Trip: `start: time` and `end: time`. The end is empty while the trip is on.
2. Cardinalities:

| Relationship | First end | Second end | Read as |
|---|---|---|---|
| Station "has" Dock | Station: `1` | Dock: `1..*` | A station has one or more docks. A dock is in 1 station. |
| Dock "holds" Bike | Dock: `0..1` | Bike: `0..1` | A dock holds at most one bike. A bike is in at most one dock. |
| Member "takes" Trip | Member: `1` | Trip: `*` | A member takes any number of trips. A trip is by 1 member. |
| Trip "uses" Bike | Trip: `*` | Bike: `1` | A bike is used on any number of trips. A trip uses 1 bike. |

3. Rules:
    - Bound: a member has at most one trip that has not ended.
    - Condition: if a member's balance is $10 or more, then the member cannot unlock a bike.
    - Also a condition: if a trip lasts more than 30 minutes, then $2 is added to the member's balance.
4. A data model has no data structures. "Many" is shown by a relationship with a cardinality. Here it is also a repeat, because a station's bikes already follow from its docks.

- "Has a bike out" is not stored. It follows from a trip with no end. Store facts, not conclusions.
- More than one model can be correct. A model with `ended: boolean` on Trip, or with a Member "has out" Bike relationship of `0..1` to `0..1`, also earns the marks.

### 4(c) Specification and tests

```ts
const STATIONS = [{ name: "A", docks: 4 }, { name: "B", docks: 6 }];
const A3: DockRef = { station: "A", dock: 3 };
const B5: DockRef = { station: "B", dock: 5 };

it("scenario (i): unlocking starts a trip and empties the dock", () => {
  const share = newBikeShare(STATIONS, {
    bikes: [{ at: A3, bike: "B7" }],
    balances: [],
  });
  share.unlock("M", A3, new Date("2026-12-18T09:00"));
  expect(share.bikeOutFor("M")).to.equal("B7");
  expect(share.bikeAt(A3)).to.equal(undefined);
});

it("scenario (ii): a member who owes $10 cannot unlock", () => {
  const share = newBikeShare(STATIONS, {
    bikes: [{ at: A3, bike: "B7" }],
    balances: [{ member: "M", owes: 10 }],
  });
  expect(() => share.unlock("M", A3, new Date("2026-12-18T09:00"))).to.throw();
  expect(share.bikeOutFor("M")).to.equal(undefined);
  expect(share.bikeAt(A3)).to.equal("B7");
});

it("scenario (iii): a 40-minute trip adds $2", () => {
  const share = newBikeShare(STATIONS, {
    bikes: [{ at: A3, bike: "B7" }],
    balances: [{ member: "M", owes: 9 }],
  });
  share.unlock("M", A3, new Date("2026-12-18T09:00"));     // builds the Given
  share.giveBack("M", B5, new Date("2026-12-18T09:40"));   // the When
  expect(share.balance("M")).to.equal(11);
  expect(share.bikeOutFor("M")).to.equal(undefined);
  expect(share.bikeAt(B5)).to.equal("B7");
});
```

How each test is built:

1. The Given lines become the `Setup` object.
2. The When line becomes one call.
3. Each Then line becomes one `expect`.

- In scenario (ii) the call is wrapped in a function: `expect(() => ...).to.throw()`. Without the wrapper, the error stops the test before `expect` runs.
- In scenario (iii) `Setup` cannot start a trip, so the Given needs a call to `unlock` 40 minutes before the return. This works because `now` is a parameter. If the code read the clock itself, the test would have to wait 40 minutes. That is controllability again.
- Do not assert things the scenario does not state, such as the balance in scenario (i).

### 4(d) Qualities and design

1. One good answer: "With 500 stations stored, an unlock request gets its response in under 200 ms."
    - Measure: the time from request to response.
    - Threshold: 200 ms.
    - Situation: 500 stations stored.
    - The numbers are made up. A stakeholder chooses the real ones.
2. The new scenario:
    - Given: the same three lines as scenario (i).
    - When: M's request to unlock dock 3 at station A arrives twice.
    - Then: M has bike B7 out, dock 3 at station A is empty, and M has one trip.
    - Quality: **fault tolerance**.
3. The design change:

| Test | Before | After |
|---|---|---|
| A balance is returned in under 10 ms. | Fails | Passes |
| A balance is still there after a restart. | Passes | Fails |

- The change harms **durability**. Memory is lost on a restart.
- A design that passes both: write every change of a balance to disk, so the disk stays the real record, and keep the `Map` as a cache of it. Fill the cache from disk on start-up and update it on every write.
- One cost: every write is slower, because it goes to disk. Other costs are one more layer, and a copy that must stay equal to the disk.
4. **False.** An import is a dependency between modules, which belongs to the static view. A connector is how two components interact while the system runs.

**If this went badly:** read sections 11 to 14 of the final review.

## Scoring

| Problem | Points | Yours |
|---|---:|---:|
| 1. Testability and test doubles | 15 | |
| 2. API design, change severity and REST | 25 | |
| 3. Design patterns | 30 | |
| 4. Modelling, specification and qualities | 30 | |
| Total | 100 | |

- For a justification, give yourself the mark only when your sentence names the course term and points at a line.
- For code, give yourself full marks only when it would compile.
