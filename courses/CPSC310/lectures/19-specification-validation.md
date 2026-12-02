# CPSC 310 — Lec 19 (Thu Nov 19) — Specification Validation

Matt was absent, so nothing on this page comes from class. The lecture notes follow [11b-specs.pdf](https://ubccpsc.github.io/310/26w1/lectures/11b-specs.pdf) (15 slides, titled "Data Models to Specs"). The closest reader chapter is [Requirements and Specifications](https://ubccpsc.github.io/310/textbook/4-modelling/specifications), whose section on validating requirements matches the lecture's title. The deck continues the camera rental model from [lecture 18](18-modelling-data.md). See "Lec 19" in the [question bank](../02-questions.md).

## Learning goals
- Write a specification from a data model, either as a sequence of REST requests or as a TypeScript test.
- Simulate how the data in a data model changes when an action happens, and explain the change.

## From a data model to a specification

### The camera model again (slides 3 and 11)
- Student has a student ID. Camera has "in for repair". Loan has "time lent".
- "has" joins Student (1) and Loan (0..3). "lends" joins Loan (0..1) and Camera (1).
- The rules are the four from lecture 18.
    - Derived: a camera is available when it is not on loan and not in for repair.
    - Derived: a loan is overdue when more than 7 days have passed.
    - Bound: a student has at most 3 loans.
    - Condition: if a camera is in for repair, then it is not on loan.

### Four representations (slides 4 and 5)
- The course moves from requirements to models to specifications to code.
- Scenarios and data models were the model step. This lecture is the specification step.
- A **data model** describes the data the system needs.
- A **specification** describes exactly how the system behaves with that data.
- A specification sits close to the implementation. It tells you clearly what has to be built.
- The question the deck asks is how code can assert one specific behaviour.
- The reader says a specification defines both what the system does and how that behaviour can be tested for correctness.

## A specification as REST requests

### The borrow scenario as requests (slide 6)
- Each Given line becomes a GET that reads the state before the action.
    - "The camera is not in for repair" becomes `GET /camera/c123`.
    - "The camera is not on loan" becomes `GET /loan?cameraId=c123`.
    - "The student has fewer than 3 cameras out" becomes `GET /loan?studentId=mycwl`.
- The When line becomes the one request that changes data, a POST.
- Each Then line becomes a GET that reads the state after.
- The deck leaves the POST and the last two GETs blank as an exercise. A fitting answer is below under In class.

### Simulating the data change (slides 7 and 8)
- Before the borrow there are two students, mycwl and othercwl, and two cameras.
    - Camera c123 is a Canon and is not in for repair.
    - Camera c111 is a Fujifilm and is in for repair.
- After mycwl borrows c123, one new Loan instance exists. It joins mycwl to c123.
- Nothing else changes. Simulating means drawing the instances before, applying only what the Then lines say, and comparing.

### Can the rules be enforced? (slide 9)
- The deck draws the state after the borrow again, next to the four rules.
- The check is to read each rule against the new instances and confirm it still holds.
- A rule that cannot be checked from the instances means the model is missing data.

## A specification as a TypeScript test

### Specifications can be implementation specific (slide 10)
- REST is one way to write the behaviour down.
- A class diagram with tests written against its types is another.

### The first class diagram (slide 12)
- Student has `studentId: string`.
- Loan has `student: Student`, `lentAt: Date` and a method `dueAt(): Date`.
- Camera has `inRepair: boolean`, `loan: Loan | undefined`, `isAvailable(): boolean` and `borrow(student): void`.
- The due date is a method, not a field, because it is derived from `lentAt`.

### Writing the scenario as a test exposes a gap (slide 13)

```ts
it("borrow camera", () => {
	const c = new Camera();
	expect(c.inRepair).to.be.false;
	expect(c.loan).to.be.undefined;
	expect(/* ??? */).to.be.below(3);
});
```

- The first two Given lines can be written against Camera.
- The third, "the student has fewer than 3 cameras out", cannot. No class can list a student's loans.
- A Given or Then line that cannot be written means the class design is missing a class or a method.

### The more complete class diagram (slides 14 and 15)
- A new class, **MediaLab**, holds `cameras: Camera[]` and has `loansFor(stu): Loan[]` and `borrow(stu, cam): void`.
- `borrow` moves from Camera to MediaLab, because the lab is the class that can see every loan and so can check the limit of 3.
- The test now builds a student, a camera and a lab, checks the three Givens, calls `m.borrow(s, c)` and then asserts the Thens.

```ts
it("borrow camera", () => {
	const s = new Student();
	const c = new Camera();
	const m = new MediaLab([c]);
	expect(c.inRepair).to.be.false;
	expect(c.loan).to.be.undefined;
	expect(m.loansFor(s)).to.have.length.below(3);
	m.borrow(s, c);
	expect(c.loan?.student).to.equal(s);
	expect(m.loansFor(s)).to.have.length(1);
});
```

- The last two lines are mine. The deck stops at a comment that says to assert the Then conditions.

## In class
- Slide 6's blanks have no answer in the deck. A fitting answer is `POST /loan` with the student ID and the camera ID in the body, then `GET /loan?cameraId=c123` to check the camera is on loan to mycwl with its due date, then `GET /loan?studentId=mycwl` to check the student has one more loan.

## Clarifications
- Slide 8 labels the new Loan "Due: 11/26". The data model stores "time lent" and derives the due date, and the deck's own class diagram makes `dueAt()` a method. On an exam, store the time lent and derive the due date.
- Slide 15 writes `expect(loans).to.be.below(3)`, but `loans` is an array, so the check needs its length: `expect(loans).to.have.length.below(3)`.
- Slide 13 calls `new Camera()` with no arguments and then expects `inRepair` to be false. That only passes if the constructor defaults it to false. A test that sets the Given state itself is clearer.
- The reader adds four properties a good specification needs: complete, consistent, precise and concise. Lecture 20's page covers them.
