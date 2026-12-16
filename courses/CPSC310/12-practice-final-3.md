# CPSC 310 — Practice final 3

- This is a third practice final. It copies the layout of the instructors' practice final on Piazza @364 part for part: the same four problems, the same kinds of question and the same marks.
- Every piece of code and every rule here is new, so you have to use the method, not remember the answers.
- It has four problems worth 100 points. You have 150 minutes.
- Do the instructors' practice final first. Their paper is the real sample; this one is extra practice in the same shape.
- Write your answers on paper and close every other tab. You may use your handwritten cheat sheet.
- The [solutions](13-practice-final-3-solutions.md) are on a separate page. Open them only when you have finished.
- On the real exam the code is in a separate booklet. Here each listing sits above its problem.

## Question types and marks

- **True or false.** Pick one. A right answer is +1, a wrong answer is -0.25, a blank is 0.
- **Multiple choice.** Pick one. A right answer earns the mark. A wrong answer or a blank earns 0.
- **Multiple answer.** Pick every option that applies. Each right pick is +0.5 and each wrong pick is -0.25.
- **Justification.** Write one or two sentences. Be exact and point at specific lines.
- **Code.** Write valid TypeScript. Pseudocode earns nothing. Most answers need under 5 lines.

| Problem | Topic | Points | Suggested time |
|---|---|---:|---:|
| 1 | Test robustness | 15 | 20 min |
| 2 | Coupling and REST | 25 | 32 min |
| 3 | Design patterns | 30 | 39 min |
| 4 | Modelling and specification | 30 | 39 min |

That leaves 20 minutes to check your work.

## Problem 1 (15 points): Test robustness, parking fees

```text
 1  /**
 2   * Returns the parking fee (in dollars) for one visit.
 3   * @param duration how long the car was parked
 4   * @param unit     the unit that duration is measured in
 5   *
 6   * The duration must be positive, and a car parked for more than
 7   * 24 h is towed instead of charged. A car that is charged pays:
 8   *   - $0 if it was parked for 0.5 h or less
 9   *   - $30 if it was parked for more than 8 h
10   *   - $12 otherwise
11   * In "min", the limits are 30, 480 and 1440 (instead of 0.5, 8 and 24).
12   *
13   * @throws {RangeError} if duration is not positive
14   * @throws {TowedError} if the car was parked too long to be charged
15   */
16  function getParkingFee(duration: number, unit: "h" | "min"): number;
```

A teammate has already written these tests.

```text
1  /* T1 */ expect(getParkingFee(2, "h")).to.equal(12);
2  /* T2 */ expect(getParkingFee(20, "min")).to.equal(0);
3  /* T3 */ expect(getParkingFee(10, "h")).to.equal(30);
4  /* T4 */ expect(getParkingFee(0.25, "h")).to.equal(0);
5  /* T5 */ expect(() => getParkingFee(0, "h")).to.throw(RangeError);
6  /* T6 */ expect(getParkingFee(600, "min")).to.equal(30);
```

### 1(a) Input partitioning (7.5 points)

Consider **input** partitioning only. For each test, list every other test that is in the same input partition. Write "None" when no other test shares its partition.

1. T1
2. T2
3. T3
4. T4
5. T5
6. T6
7. Write one test that covers an input partition no existing test covers, or write "None" if every input partition is covered (code).

### 1(b) Output partitioning (7.5 points)

Consider **output** partitioning only. For each test, list every other test that is in the same output partition. Write "None" when no other test shares its partition.

1. T1
2. T2
3. T3
4. T4
5. T5
6. T6
7. Write one test that covers an output partition no existing test covers, or write "None" if every output partition is covered (code).

## Problem 2 (25 points): Coupling and REST, room bookings

```text
 1  interface Booking {
 2    roomId: string;
 3    date: string;
 4    slot: string;
 5    userId: string;
 6  }
 7
 8  class BookingStore {
 9    private bookings: Booking[] = [];
10
11    public reserve(
12      roomId: string,
13      date: string,
14      slot: string,
15      userId: string
16    ): boolean {
17      const taken = this.bookings.some(b =>
18        b.roomId === roomId && b.date === date && b.slot === slot
19      );
20      if (taken) return false;
21      this.bookings.push({ roomId, date, slot, userId });
22      return true;
23    }
24
25    public whoHas(
26      roomId: string,
27      date: string,
28      slot: string
29    ): string | undefined {
30      return this.bookings.find(b =>
31        b.roomId === roomId && b.date === date && b.slot === slot
32      )?.userId;
33    }
34  }
35
36  class BookingDesk {
37    constructor(private store: BookingStore) {}
38
39    public bookMorning(roomId: string, date: string, userId: string): boolean {
40      return this.store.reserve(roomId, date, "morning", userId);
41    }
42
43    public bookAfternoon(roomId: string, date: string, userId: string): boolean {
44      return this.store.reserve(roomId, date, "afternoon", userId);
45    }
46
47    public bookWeek(roomId: string, dates: string[], userId: string): number {
48      let made = 0;
49      for (const d of dates) {
50        if (this.store.reserve(roomId, d, "morning", userId)) made++;
51      }
52      return made;
53    }
54
55    public isFree(roomId: string, date: string, slot: string): boolean {
56      return this.store.whoHas(roomId, date, slot) === undefined;
57    }
58  }
```

The team decides to change the `reserve()` signature from this:

```ts
reserve(roomId: string, date: string, slot: string, userId: string): boolean
```

to this:

```ts
reserve(userId: string, roomId: string, date: string, slot: string): boolean
```

### 2(a) Degree (2 points)

How many call sites in `BookingDesk` must be modified to keep the existing behaviour?

### 2(b) Connascence (1 point, multiple choice)

Which type of connascence best describes the dependency between `BookingDesk` and `reserve()`?

- A. Name
- B. Type
- C. Position
- D. Value
- E. Algorithm

### 2(c) Justification (3 points)

Briefly justify your answer to 2(b).

### 2(d) A missed call (2 points, multiple choice)

A developer changes the `reserve()` signature but forgets to update the calls in `BookingDesk`. What happens?

- A. The TypeScript compiler flags the issue.
- B. The compiler does not flag the issue, and the code throws an error when run.
- C. The compiler does not flag the issue, and the code behaves incorrectly without throwing an error.

### 2(e) Refactor (9 points)

Refactor `reserve()` so that the code is safe from future signature changes like this one.

1. Write your refactored `reserve()` signature and implementation (code).
2. For each other line that must change because of your refactoring, give the line number and the updated code (code).
3. Briefly justify why your refactoring improves the coupling.

### 2(f) REST (8 points)

The team also exposes the bookings as a REST API.

```text
// Lists all rooms.
GET /rooms
  → 200 [ { "name": "Maple", "seats": 8 }, { "name": "Cedar", "seats": 4 } ]

// Lists the bookings for a room.
GET /rooms/:roomId/bookings
  → 200 [ { "id": "b1", "date": "2026-12-18", "slot": "morning",
            "url": "/rooms/R101/bookings/b1" } ]
  → 404 if the room does not exist

// Creates the booking, or replaces it if it already exists.
PUT /rooms/:roomId/bookings/:bookingId
  { "date": "2026-12-18", "slot": "morning", "userId": "u7" }
  → 200 { "id": "b1", "date": "2026-12-18", "slot": "morning" }

// Cancels the room's most recently created booking.
DELETE /rooms/:roomId/bookings/latest
  → 200 { "cancelled": "b2" }
  → 404 if the room has no bookings
```

1. Does this API violate the idempotency conventions of REST? If so, give a sequence of requests that shows the violation. If not, justify why.
2. Does this API violate connectedness? If so, give a sequence of requests up to the point where you cannot go any further. If not, give a sequence of requests that shows connectedness.

## Problem 3 (30 points): Design patterns, team costs

```text
 1  class Employee {
 2    constructor(
 3      public name: string,
 4      public salary: number,
 5    ) {}
 6  }
 7
 8  class Team {
 9    public members: (Employee | Team)[] = [];
10    constructor(public name: string) {}
11
12    cost(): number {
13      let total = 0;
14      for (const m of this.members) {
15        if (m instanceof Employee) total += m.salary;
16        else if (m instanceof Team) total += m.cost();
17      }
18      return total;
19    }
20
21    headcount(): number {
22      let total = 0;
23      for (const m of this.members) {
24        if (m instanceof Employee) total += 1;
25        else if (m instanceof Team) total += m.headcount();
26      }
27      return total;
28    }
29  }
```

You maintain the budget tool for a company. A `Team` can hold `Employee`s and other `Team`s, for example an "Engineering" team that holds a "Web" team and one employee.

A feature request has come in to support **contractors**. A contractor costs their hourly rate times their hours, and does not count toward the headcount. Contractors are represented by this new class, used exactly as written:

```ts
class Contractor {
  constructor(
    public name: string,
    public hourlyRate: number,
    public hours: number,
  ) {}
}
```

### 3(a) Pre-analysis (5 points)

Consider adding this feature directly to the listing above. In terms of specific lines of code and class concepts, briefly describe the changes that would have to be made to `Team`.

### 3(b) Refactoring (15 points, code)

To make `Team` easier to extend, a developer refactors the code with the Composite pattern and introduces the `OrgUnit` interface.

1. Complete the refactored `Team` by filling in the two bodies. Your code must leave `Team` oblivious to the types of the members it holds.

    ```ts
    interface OrgUnit {
      cost(): number;
      headcount(): number;
    }

    class Team implements OrgUnit {
      public members: OrgUnit[] = [];
      constructor(public name: string) {}

      cost(): number {
        let total = 0;
        // (your code)
        return total;
      }

      headcount(): number {
        // (your code)
      }
    }
    ```

2. Re-implement `Employee` and `Contractor` so that the feature needs zero changes to the refactored `Team`.

### 3(c) Post-analysis (7 points, multiple answer)

A second feature is requested: `names(): string[]`, which returns the name of every employee and contractor in a `Team`, including those inside nested teams.

1. In the **original** code, with contractor support added directly, which of these must be changed to implement `names`?
    - A. `Employee`
    - B. `Contractor`
    - C. `Team`
2. In the **refactored** code, which of these must be changed to implement `names` in line with the pattern from 3(b)?
    - A. `OrgUnit`
    - B. `Employee`
    - C. `Contractor`
    - D. `Team`

### 3(d) True or false (3 points)

1. In the refactored code, `Team` is the composite, and `Employee` and `Contractor` are leaves.
2. After the refactoring, adding a fourth kind of member, `Intern`, needs a change to `Team`.
3. After the refactoring, adding a new operation such as `names()` touches fewer classes than it did in the original code.

## Problem 4 (30 points): Modelling and specification, parcel lockers

You have been asked to build LockerBank, the software for a wall of parcel lockers. These are the rules.

- A locker bank has a positive number of lockers, numbered from 1. The number is chosen when the bank is installed.
- Each locker is either small or large.
- A locker is either empty or holds exactly one parcel.
- Each parcel is either small or large, and has a pickup code.
- No two parcels in the bank have the same pickup code.
- A courier drops a parcel off into an empty locker. A large parcel fits only a large locker. A small parcel fits either size.
- If no empty locker fits the parcel, the drop-off is refused.
- A recipient picks a parcel up by entering its code at the bank's one keypad. The locker opens and becomes empty.
- The bank counts the wrong codes entered in a row. A correct code sets the count back to 0.
- Once the count reaches 3 the keypad is locked, and no pickup is allowed.

### 4(a) Scenarios (12 points)

Your teammate started these scenarios but did not finish them. Fill in each blank from the rules. Include every detail that is needed and nothing extra.

**Scenario (i).** The bank has two lockers. Locker 1 is small and locker 2 is large.

- Given:
    - Locker 1 is empty.
    - Locker 2 holds a small parcel with the code "K7".
    - The wrong-code count is 2.
- When:
    - A recipient enters the code "K7".
- Then:
    - The wrong-code count is ________.
    - ________

**Scenario (ii).** The bank has two lockers. Locker 1 is small and locker 2 is large.

- Given:
    - Locker 1 is empty.
    - ________
- When:
    - A courier attempts to drop off a large parcel with the code "Z9".
- Then:
    - No locker changes.

**Scenario (iii).** The bank has one locker. Locker 1 is small.

- Given:
    - Locker 1 holds a small parcel with the code "K7".
    - The wrong-code count is 2.
- When:
    - A recipient enters the code "Q1".
- Then:
    - The wrong-code count is ________.
    - ________

### 4(b) Data model (8 points)

Your teammate also started the data model. Fill in the missing properties, with a type for each, and the missing cardinalities, so that every piece of information in the rules can be represented. Remember that a data model has no data structures. You may not need every blank.

| Entity | Properties so far | Missing properties |
|---|---|---|
| LockerBank | (none) | ________ |
| Locker | `number: number` | ________ |
| Parcel | `code: string` | ________ |

| Relationship | First end | Second end |
|---|---|---|
| LockerBank "has" Locker | LockerBank: `1` | Locker: ____ |
| Locker "holds" Parcel | Locker: `1` | Parcel: ____ |

### 4(c) Specification and tests (10 points, code)

Here is a TypeScript interface for LockerBank.

```text
 1  type Size = "small" | "large";
 2
 3  /** A starting state for a locker bank, for use in tests.
 4   *  lockers[0] is locker 1, lockers[1] is locker 2, and so on. */
 5  interface LockerSetup {
 6    lockers: { size: Size; parcel?: { code: string; size: Size } }[];
 7    wrongAttempts: number;
 8  }
 9
10  interface LockerBank {
11    /** @returns true if and only if the locker holds a parcel */
12    isOccupied(locker: number): boolean;
13
14    /** @returns the number of lockers that hold no parcel */
15    countEmpty(): number;
16
17    /** @returns the number of wrong codes entered in a row */
18    getWrongAttempts(): number;
19
20    /** @returns true if and only if the wrong-code count is at least 3 */
21    isLocked(): boolean;
22
23    /**
24     * Puts a parcel into the lowest-numbered empty locker that it fits.
25     * @throws Error if
26     *   no empty locker fits the parcel, or the code is already
27     *   used by a parcel in the bank.
28     * @post
29     *   That locker holds the parcel.
30     * @returns the number of that locker
31     */
32    dropOff(size: Size, code: string): number;
33
34    /**
35     * Enters a pickup code at the keypad.
36     * @throws Error if the keypad is locked
37     * @post
38     *   If the code matches a parcel, its locker is empty and the
39     *   wrong-code count is 0. Otherwise no locker changes and the
40     *   wrong-code count increases by 1.
41     * @returns the number of the opened locker, or undefined if
42     *   the code matched no parcel
43     */
44    pickUp(code: string): number | undefined;
45  }
46
47  /**
48   * Creates a locker bank in the given starting state.
49   * @throws Error if
50   *   setup has no lockers, or puts a large parcel in a small
51   *   locker, or gives two parcels the same code.
52   */
53  function newBank(setup: LockerSetup): LockerBank;
```

Using the interface, write mocha tests (with chai's `expect`) for the three scenarios in 4(a). Assert only what each scenario states.

```ts
import { expect } from "chai";
import { newBank } from "./LockerBank";

describe("LockerBank", () => {
  it("scenario (i): a correct code empties the locker and clears the count", () => {
    // (your code)
  });

  it("scenario (ii): a parcel that fits nowhere is refused", () => {
    // (your code)
  });

  it("scenario (iii): a third wrong code locks the keypad", () => {
    // (your code)
  });
});
```
