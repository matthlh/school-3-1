# CPSC 310 — Practice final 3: solutions

- These are the solutions to [practice final 3](12-practice-final-3.md). Do not read them before you finish it.
- Every code answer here was compiled with the TypeScript compiler in strict mode, and every test was run and passed against a working implementation.
- Each answer says where its method comes from. "Instructors' solution" means the sample solution to the instructors' practice final (Piazza @364), which answers the same kind of part.
- One answer, 3(c) part 1, is uncertain. It is marked clearly, with both readings.
- Other answers can earn full marks when they do the same job.

## Problem 1: Test robustness

### How the instructors partition inputs

- The instructors' solution splits the weight in their problem into three classes only: not positive, can be shipped, and too heavy. It does not split the valid weights by price.
- It then multiplies by the two units, which gives 6 input partitions.
- So a $10 parcel and a $25 parcel in the same unit share an input partition. The price bands matter only for output partitioning.
- Here the three duration classes are: not positive, charged, and too long. Times two units, that is 6 input partitions.

| Test | Duration class | Unit | Output |
|---|---|---|---|
| T1 | charged | h | $12 |
| T2 | charged | min | $0 |
| T3 | charged | h | $30 |
| T4 | charged | h | $0 |
| T5 | not positive | h | RangeError |
| T6 | charged | min | $30 |

- T6 is the one to check by hand. 600 minutes is 10 hours, which is over 8 hours and under 24, so it is charged $30.

### 1(a) Input partitioning

1. T1: **T3 and T4.**
2. T2: **T6.**
3. T3: **T1 and T4.**
4. T4: **T1 and T3.**
5. T5: **None.**
6. T6: **T2.**
7. Three input partitions are not covered: too long in hours, too long in minutes, and not positive in minutes. Any one of them earns the marks.

```ts
expect(() => getParkingFee(30, "h")).to.throw(TowedError);
```

- Source: the instructors' solution to their 1(a), which groups three valid kilogram tests with different fees into one input partition.

### 1(b) Output partitioning

- There are 5 output partitions: `RangeError`, `TowedError`, $0, $12 and $30. The instructors' solution counts the two errors and the three fees the same way.

1. T1: **None.** It is the only $12 test.
2. T2: **T4.** Both return $0.
3. T3: **T6.** Both return $30.
4. T4: **T2.**
5. T5: **None.** It is the only `RangeError` test.
6. T6: **T3.**
7. `TowedError` is the only output that no test covers.

```ts
expect(() => getParkingFee(2000, "min")).to.throw(TowedError);
```

- The unit changes the input partition but not the output partition. That is why T2 and T4 are apart in 1(a) and together in 1(b).
- If this went badly, read [section 6](09-final-review.md#6-choosing-tests-that-catch-mistakes) of the final review.

## Problem 2: Coupling and REST

### 2(a) Degree

**3.**

- The calls to `reserve()` are on lines 40, 44 and 50.
- Line 56 calls `whoHas()`, whose signature did not change, so it does not count.
- Source: the instructors' solution counts the call sites of the changed method, and answers 3 for three calls.

### 2(b) Connascence

**C. Position.**

### 2(c) Justification

- The callers and `reserve()` must agree on the order of four string arguments.
- Nothing but the order says which string is the room, the date, the slot or the user.
- Source: the instructors' justification is that callers must agree that the string arguments are provided in the correct semantic order.

### 2(d) A missed call

**C.** The compiler does not flag it, and the code behaves incorrectly without throwing.

- All four parameters are strings, so the old calls still type-check.
- Line 40 now stores the room id as the user, the date as the room, `"morning"` as the date and the user id as the slot.
- I ran this. `whoHas("R101", "2026-12-18", "morning")` returns `undefined` after the booking, so `isFree` says a booked room is free. A second user can also book the same room and slot, because the stored slot is now the user id.
- No line throws.

### 2(e) Refactor

Part 1. Take one object instead of four positional arguments.

```ts
public reserve(booking: Booking): boolean {
  const taken = this.bookings.some(b =>
    b.roomId === booking.roomId &&
    b.date === booking.date &&
    b.slot === booking.slot
  );
  if (taken) return false;
  this.bookings.push(booking);
  return true;
}
```

Part 2. The three call sites change.

```ts
// line 40
return this.store.reserve({ roomId, date, slot: "morning", userId });
// line 44
return this.store.reserve({ userId, slot: "afternoon", date, roomId });
// line 50
if (this.store.reserve({ roomId, date: d, slot: "morning", userId })) made++;
```

- Line 44 lists the keys in a different order on purpose. It means the same thing as line 40's order.

Part 3. Justification.

- Each value is now matched by its key, so the order no longer matters.
- The compiler checks the keys: a missing or misspelt key is a compile error.
- Connascence of position has become connascence of name, which is weaker.
- This does not stop every mistake. `{ roomId: userId, userId: roomId }` still compiles. The mistake is now visible on the line.
- Source: the instructors' solution refactors to an object parameter and justifies it this way: the caller provides an object, the compiler can check the keys, and order does not matter in objects.

### 2(f) REST

Part 1. **Yes, it violates idempotency.** `DELETE` should leave the same state when it is sent twice, and `DELETE .../latest` does not.

```text
PUT /rooms/R101/bookings/b1    { "date": "2026-12-18", "slot": "morning", "userId": "u7" }
PUT /rooms/R101/bookings/b2    { "date": "2026-12-18", "slot": "afternoon", "userId": "u7" }
DELETE /rooms/R101/bookings/latest    → cancels b2. The room has b1.
DELETE /rooms/R101/bookings/latest    → cancels b1. The room has nothing.
```

- The last two requests are identical, and the state after the second differs from the state after the first.
- The two `PUT` requests are idempotent. Sending either again replaces the booking with the same values.
- Source: the convention that GET, PUT and DELETE are idempotent is in [section 10](09-final-review.md#10-designing-web-requests-around-things-http-and-rest) of the final review. The instructors' solution proves a violation the same way, with one request sent twice.

Part 2. **Yes, it violates connectedness.**

```text
GET /rooms    → 200 [ { "name": "Maple", "seats": 8 }, { "name": "Cedar", "seats": 4 } ]
```

- The client is stuck after this one request.
- The response gives no room id and no link, so the client cannot build `/rooms/:roomId/bookings`.
- The bookings list is fine. It returns an `id` and a `url` for each booking.
- Source: the instructors' solution stops at the first response that returns no ids or links for the next request.

## Problem 3: Design patterns

### 3(a) Pre-analysis

- Widen the union on line 9 to `(Employee | Contractor | Team)[]`.
- Add an `else if (m instanceof Contractor)` branch after lines 15 and 16 in `cost()`, adding `m.hourlyRate * m.hours`.
- `headcount()` needs no new line, because a contractor adds 0. That is only true by luck, and the reader of the code cannot tell that contractors were considered.
- The class concept to name: `Team` checks the type of each member in every method. Each new kind of member scatters a change across every method of `Team` and tangles each method with the details of every kind.
- Source: the instructors' pre-analysis answer says to add a special case in each method, and that this scatters changes across the methods and tangles each one.

### 3(b) Refactoring

Part 1.

```ts
cost(): number {
  let total = 0;
  for (const m of this.members) {
    total += m.cost();
  }
  return total;
}

headcount(): number {
  let total = 0;
  for (const m of this.members) {
    total += m.headcount();
  }
  return total;
}
```

- There is no `instanceof`. That is what "oblivious to the types" asks for.

Part 2.

```ts
class Employee implements OrgUnit {
  constructor(public name: string, public salary: number) {}
  cost(): number { return this.salary; }
  headcount(): number { return 1; }
}

class Contractor implements OrgUnit {
  constructor(
    public name: string,
    public hourlyRate: number,
    public hours: number,
  ) {}
  cost(): number { return this.hourlyRate * this.hours; }
  headcount(): number { return 0; }
}
```

- I ran this on an Engineering team holding a Web team (one $90,000 employee and one contractor at $50 for 100 hours) and one $100,000 employee. The cost is $195,000 and the headcount is 2.
- Source: the instructors' solution has the same shape. The group loops and calls the interface method, and each leaf implements the interface with one line per method.

### 3(c) Post-analysis

Part 2 first, because it is certain. **A, B, C and D: all four.**

- `names()` goes into the `OrgUnit` interface, so every class that implements it must add the method.
- Source: the instructors' solution ticks all four for the same question.

Part 1 is **uncertain**.

- Reading the code, only **C, `Team`**, has to change. `names()` would be one more method in `Team` with one more `instanceof` chain, and it can read `m.name` from the public fields of `Employee` and `Contractor`.
- The instructors' solution to the same question about their code ticks **all three** classes. Their solution gives no reason.
- I cannot tell which reading they will mark on the final. `Team` is right under both readings, so tick it for certain.
- This is worth a question on Piazza before Friday: "In practice final 3(c)(i), why do `Assignment` and `PassFailAssignment` have to change in the original code?"

### 3(d) True or false

1. **True.** The composite holds components. A leaf is a single object with no children.
2. **False.** `Intern` is one new class that implements `OrgUnit`. `Team` does not change.
3. **False.** It touches all four in the refactored code. Composite makes a new kind of member cheap and a new operation expensive.

- Source: the terms and the trade-off are in [section 7](09-final-review.md#7-making-a-likely-change-easier-design-patterns) of the final review, from lectures 8 and 9.

## Problem 4: Modelling and specification

### 4(a) Scenarios

**Scenario (i).**

- The wrong-code count is **0**.
- **Locker 2 is empty.**
- "Locker 1 is still empty" is extra. Leave it out.

**Scenario (ii).**

- Missing Given: **Locker 2 holds a parcel.**
- Without that line the drop-off would succeed, because an empty large locker fits a large parcel. The Given must contain the reason the action fails.

**Scenario (iii).**

- The wrong-code count is **3**.
- **The keypad is locked.**
- "Locker 1 still holds its parcel" is true and may be added.

- Source: the instructors' solution fills its scenarios the same way. A blank in a Then is every effect the rules give for that action. A blank in a Given is the missing fact that makes the Then true.

### 4(b) Data model

| Entity | Properties |
|---|---|
| LockerBank | `wrongAttempts: number` |
| Locker | `number: number`, `size: string` |
| Parcel | `code: string`, `size: string` |

| Relationship | First end | Second end |
|---|---|---|
| LockerBank "has" Locker | LockerBank: `1` | Locker: `1..*` |
| Locker "holds" Parcel | Locker: `1` | Parcel: `0..1` |

- `1..*` because the bank has a positive number of lockers. `0..1` because a locker is empty or holds exactly one parcel.
- Do not write `lockers: Locker[]` in LockerBank. The relationship line already says a bank has lockers, and a data model has no data structures.
- Do not add `empty: boolean` to Locker or `locked: boolean` to LockerBank. Both can be worked out from what is already there.
- Rules such as "a large parcel fits only a large locker" and "no two parcels share a code" cannot be shown in the tables. They are written beside the model.
- Source: the instructors' solution fills in one or two plain fields per entity with simple types, and the cardinality at each blank end.

### 4(c) Specification and tests

```ts
it("scenario (i): a correct code empties the locker and clears the count", () => {
  const bank = newBank({
    lockers: [
      { size: "small" },
      { size: "large", parcel: { code: "K7", size: "small" } },
    ],
    wrongAttempts: 2,
  });
  bank.pickUp("K7");
  expect(bank.getWrongAttempts()).to.equal(0);
  expect(bank.isOccupied(2)).to.be.false;
});

it("scenario (ii): a parcel that fits nowhere is refused", () => {
  const bank = newBank({
    lockers: [
      { size: "small" },
      { size: "large", parcel: { code: "K7", size: "large" } },
    ],
    wrongAttempts: 0,
  });
  expect(() => bank.dropOff("large", "Z9")).to.throw(Error);
  expect(bank.isOccupied(1)).to.be.false;
  expect(bank.isOccupied(2)).to.be.true;
});

it("scenario (iii): a third wrong code locks the keypad", () => {
  const bank = newBank({
    lockers: [{ size: "small", parcel: { code: "K7", size: "small" } }],
    wrongAttempts: 2,
  });
  bank.pickUp("Q1");
  expect(bank.getWrongAttempts()).to.equal(3);
  expect(bank.isLocked()).to.be.true;
});
```

The method, the same for every test:

1. Build the Given with the setup object. Each Given line becomes one field.
2. Do the When with one call.
3. Write one `expect` for each Then line, and no others.

- In scenario (ii) the call sits inside `() => …`, because `expect(...).to.throw` needs a function to call.
- In scenario (ii), "no locker changes" becomes two checks, one per locker. `expect(bank.countEmpty()).to.equal(1)` is also acceptable.
- Source: the instructors' solution builds a setup object, makes one call and asserts only what the scenario states.
- If this went badly, read [section 11](09-final-review.md#11-describing-the-system-before-coding-modelling) and [section 12](09-final-review.md#12-turning-a-model-into-checkable-behaviour-specification) of the final review.
