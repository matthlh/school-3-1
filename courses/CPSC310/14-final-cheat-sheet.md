# CPSC 310 final cheat sheet

- The exam allows one handwritten sheet, 8.5 by 11, both sides. Copy this page by hand.
- Side 1 holds the four problem shapes the instructors' practice final used.
- Side 2 holds the modelling problem and everything else.
- If you run out of room, drop blocks from the end of side 2 first.
- The code here is new. None of it comes from the exam papers or the slides.
- The long version of every block is in the [final review](09-final-review.md).

## Side 1

### 1. Which tests share a partition

| View | How to make the groups |
|---|---|
| **Input** | For each parameter: one group for valid, and one for each way of being invalid. A fixed set such as `"kg" \| "lb"` is one group per value. Multiply the counts. |
| **Output** | One group for each different return value. One group for each kind of error. |

- Never split the inputs by the result they lead to. Price tiers are outputs.
- Two tests share an input group when every argument falls in the same group.
- Two tests share an output group when they expect the same result.
- A test that is alone in its group gets "None".
- For "a partition no test covers": cross off the groups the tests use, then write a test for one that is left.
- A boundary test uses the value on each side of an edge.

```ts
expect(fee(3, "kg")).to.equal(10);
expect(() => fee(-4, "kg")).to.throw(RangeError);
```

### 2. A signature change

| Asked | Write |
|---|---|
| Degree | The number of call sites. Count places in the code. A call in a loop is one. |
| Connascence | The strongest that is true. Order: Name, Type, Value, Position, Algorithm. |
| Parameters of one type reordered | Position. |
| Calls not updated | It compiles, nothing throws, and the behaviour is wrong. |
| Refactor | One object parameter. |
| Why it is better | Position becomes Name. Order no longer matters. The compiler catches a wrong or missing key. |

```ts
book({ roomId, guestId, nights }: Booking): void { }
book({ roomId, guestId, nights: 2 });
```

- `{ roomId }` is short for `{ roomId: roomId }`.
- Name and Type break the build. Value, Position and Algorithm run and are wrong.

### 3. REST

| Method | Meaning | Same state if sent twice |
|---|---|---|
| GET | Read. Never changes data. | Yes |
| PUT | Store this at this URL. The client picks the URL. | Yes |
| POST | Create. The server picks the URL. | No |
| DELETE | Remove. | Yes |

| Code | Meaning |
|---|---|
| 200, 201, 204 | Worked. Created. Worked with no body. |
| 202 | Accepted, the work is still running. |
| 400, 404, 422 | Unreadable body. Nothing there. Readable body that breaks a rule. |
| 500 | The server failed. |

| Constraint | Rule | Proof of a violation |
|---|---|---|
| **Uniform interface** | Standard methods with their standard meaning. URLs name things. | A verb in a path. A GET that changes data. |
| **Idempotency** | The same request twice leaves the same state as once. | Write the request twice and show the state after each. A PUT that adds. A toggle. |
| **Statelessness** | The server does not need to remember this client's earlier requests. | A `/next` or `/more` route. |
| **Connectedness** | Responses include links to related resources. The client never builds a URL. | Walk from the top route. Stop at the first response with no link to what comes next. |

- A response that returns only ids breaks connectedness. The instructors set this definition for the exam on Piazza @379.
- Idempotency is about the state on the server. A second DELETE that answers 404 is still idempotent.

### 4. Design patterns

| Clue in the story | Pattern | The new class holds |
|---|---|---|
| A library or old API you cannot change, with the wrong method names | **Adapter** | One object of a different type |
| A tree. Groups inside groups. A total of everything under it. | **Composite** | A list of its own interface |
| Optional extras in any combination | **Decorator** | One object of its own interface |
| A status. The same `if (this.status ...)` in every method. | **State** | One state object, and `setState` |

- **Scatter**: one feature needs edits in several places.
- **Tangle**: one method mixes the rules of several types.
- **Oblivious**: the caller has no `instanceof` and names no concrete class.
- **Open/Closed Principle**: add a new class, do not edit the old ones.
- Pre-analysis sentence: "Adding X needs a new branch in each method of Y, at lines a and b, and a change to the type on line c. That scatters the change and tangles each method."

```ts
interface Item { size(): number; }
class Doc implements Item {
  constructor(private bytes: number) {}
  size(): number { return this.bytes; }
}
class Folder implements Item {
  items: Item[] = [];
  size(): number {
    let total = 0;
    for (const i of this.items) total += i.size();
    return total;
  }
}
```

| Pattern | The one line to remember |
|---|---|
| Decorator | `cost(): number { return this.inner.cost() + 1; }` |
| State, in the context | `press(): void { this.state.press(this); }` |
| State, in one state | `press(l: Light): void { l.setState(new On()); }` |
| Adapter | `units(): number { return this.depot.inventory().length; }` |

| Change | Code with `instanceof` | Code with the pattern |
|---|---|---|
| A new type | A new branch in every method | One new class, no other edits |
| A new operation | One class changes | The interface and every class change |

- Cost of any pattern: more classes and one more layer to read. It is not worth it when no new type is coming.

## Side 2

### 5. Scenarios, data model and tests

| Part | What it is |
|---|---|
| **Given** | The state before. |
| **When** | One action by one actor. |
| **Then** | Everything the action changed. |

- Blank Then: what moved, what was removed, each score or counter, whose turn it is, whether something is now over or full.
- Refused action: the Then says nothing changes. A blank Given is the fact that makes the action illegal.
- Leave out what the action does not touch.

| Data model term | Rule |
|---|---|
| Entity | A kind of thing with its own data. |
| Property | One simple value with a type, such as `score: number`. |
| Relationship | A line between two entities with a cardinality at each end: `1`, `2`, `0..*`. |

- "Has many" is a relationship, never a list property.
- Do not store what follows from other facts, such as "full" or "game over".
- A data model has no operations.

```ts
it("name", () => {
  const shop = newShop(setup);                    // Given
  shop.buy("pen", 2);                             // When
  expect(shop.count("pen")).to.equal(2);          // Then
  expect(shop.isOpen()).to.be.true;
  expect(shop.items()).to.deep.equal([{ id: "pen" }]);
  expect(() => shop.buy("pen", -1)).to.throw(Error);
});
```

- Objects and arrays need `.to.deep.equal`.
- A call that should throw goes inside `() =>`.
- Use the numbering the interface comments give, such as rows from 1.
- One `expect` for each Then line.

| Rule in a specification | Tested |
|---|---|
| Invariant: always true between operations | Yes |
| Precondition: the caller's job, not checked | No |
| Postcondition: what is promised after, and what stays the same | Yes |
| Exceptional case: checked by the operation, with a stated result | Yes |

### 6. Testability, DIP, test doubles, LSP

- **Controllability**: can the test choose the inputs? Broken by `new Date()`, `Math.random()` or `new Database()` inside the method.
- **Observability**: can the test see the result? Broken by `void`, `console.log`, a private field or a file.
- **DIP**: depend on an interface, and pass the real object in through the constructor.
- A **stub** fixes what comes in. A **spy** records what goes out.

```ts
constructor(private clock: Clock, private mail: Mailer) {}

const stub: Clock = { now: () => new Date(2026, 0, 1, 9) };
class SpyMail implements Mailer {
  sent: string[] = [];
  send(m: string): void { this.sent.push(m); }
}
expect(spy.sent).to.deep.equal(["Hello"]);
```

| LSP | Child weakens it | Child strengthens it |
|---|---|---|
| Precondition | Fine | **Violation**: it refuses an input the parent took |
| Postcondition | **Violation**: it does less than the parent promised | Fine |

- Clue for LSP: `extends`, and a child method with an extra `if (...) throw`.
- Compiling does not prove LSP holds.

### 7. API change

| Severity | When | 2.4.3 becomes |
|---|---|---|
| MAJOR | An old caller breaks: removed, renamed, new required parameter, changed type, throws where it returned. | 3.0.0 |
| MINOR | Something new that old callers can ignore. | 2.5.0 |
| PATCH | A bug fix so it matches the docs. | 2.4.4 |
| NONE | Private code only. | 2.4.3 |

- Rewrite a MAJOR as a MINOR: add a parameter with a default that keeps the old behaviour.

```ts
on(event: string, handler: () => void, priority: number = 0): void
count(event: string, strict: boolean = true): number
```

- The four principles: information hiding, obliviousness, easy to use and hard to misuse, contract completeness.

### 8. Qualities and architecture

- A **non-functional requirement** says how well. It needs a measure, a threshold and a situation.
- Example: "With 1,000 visits stored, the list answers in under 200 ms."

| The normal scenario assumes the request is | Break it to test |
|---|---|
| Sent once | Fault tolerance |
| Well-formed | Robustness |
| A normal size | Performance |
| Finished before anything fails | Durability |
| The only one at that moment | Integrity |
| From someone allowed | Security |
| From the current client version | Compatibility |

- **Cache**: a copy in memory makes reads fast. Say when it is refreshed, such as clearing it on every write.
- **Long work**: answer 202 with an id, work in the background, and the client sends GET for that id.
- State kept only in memory is lost on a restart. That costs durability.
- **Static view**: modules joined by dependencies. **Dynamic view**: components joined by connectors.
- For a trade-off, say what each option gives up. The stakeholder decides.

### 9. Short facts

| Topic | Fact |
|---|---|
| Cohesion bindings | Data: same variable. Logic: same `if` block. Order: swapping the lines breaks it. |
| Coverage, 2 separate `if`s | Line 1 test, branch 2, path 4. |
| Coverage, a chain of 3 | Line 3, branch 3, path 3. |
| Boundaries | The core holds the rules and defines a port (an interface). An adapter at the edge implements it and does the file or network work. |
| Waterfall | One phase after another. Feedback comes late. |
| Agile | Working software, customer collaboration, responding to change. |
| Scrum | Fixed sprints, product owner, scrum lead, daily standup, review, retrospective. |
| Kanban | Continuous flow with limits on work in progress. |
| TDD | Write a failing test, make it pass, refactor. |

### 10. Marks

| Kind | Rule |
|---|---|
| True or false | Always answer. Right is +1 and wrong is -0.25. |
| Multiple answer | Tick an option when you are more than one-in-three sure. |
| Code box | Valid TypeScript only. Pseudocode earns nothing. |
| Justification | One or two sentences that name a line or a method. |
| Time | 15 points is about 20 minutes. 25 is about 32. 30 is about 39. |
