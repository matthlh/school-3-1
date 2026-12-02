# CPSC 310 — Lec 20 (Tue Nov 24) — Non-Functional Requirements

Matt was absent, so nothing on this page comes from class. The lecture notes follow [12a-non-func-reqs.pdf](https://ubccpsc.github.io/310/26w1/lectures/12a-non-func-reqs.pdf) (20 slides; slides 6 to 11 repeat one table as it builds). The reader chapter is [Requirements and Specifications](https://ubccpsc.github.io/310/textbook/4-modelling/specifications), whose Requirements section defines functional and non-functional requirements. The example is the D4 room scheduler from the project. See "Lec 20" in the [question bank](../02-questions.md).

## Learning goals
- Tell a non-functional requirement apart from a functional one.
- Turn a vague quality into a specific requirement that can be checked.
- Find quality problems in an API by asking what it quietly assumes.

## Function and quality

### The registrar's complaint (slide 3)
- In the D4 story every feature works.
- The registrar is still unhappy. Schedules vanish when the page reloads, and building one schedule sends dozens of requests, which is slow and sometimes fails at peak times.
- The problem is not what the system does. It is how well it does it.

### Quality attributes (slide 4)
- A **functional requirement** says what the system does, such as "assigns each section a room and a time slot".
- A **non-functional requirement** says how well it does it, such as "within a few seconds".
- The kinds of "how well" are called **quality attributes**. The deck names performance, reliability, durability, security, usability and compatibility.

| Function | Quality added to it |
|---|---|
| Assigns each section a room and time slot. | It finishes within a few seconds. |
| Saves a schedule. | The schedule is still there after a restart. |
| Lists saved schedules. | An old frontend can still read the list. |

- The reader calls non-functional requirements properties the system must have, the "ilities".
- The reader adds that a requirement says what the system does, never how. "Sortable in $$O(n \log n)$$ time" is a requirement. "Sorted with quicksort" is not.

## Making a quality checkable

### Three parts of a non-functional requirement (slide 5)
- A **measure**: something that can be observed.
- A **threshold**: the value that separates pass from fail.
- A **specific situation**: the scenario or test case it is checked in.

### Vague to specific (slides 6 to 11)

| Quality | Vague | Specific |
|---|---|---|
| Durability | Do not lose work. | A schedule can be opened after a restart. |
| Fault tolerance | Handle flaky wifi. | Two identical requests create just one schedule. |
| Usability | Give helpful errors. | A malformed request gets a response that reports it. |
| Performance | Be fast. | With 999 sections, the response comes in under a set number of milliseconds. |

- The deck leaves the performance threshold blank. The stakeholder picks it.
- The reader says the same thing in its own words: a requirement that cannot be validated, such as "the system shall be performant", is restated with a concrete target, such as peak memory or throughput.
- A measurable requirement also gives the team a clear definition of done.

## Finding NFRs by breaking assumptions

### What the happy path assumes (slides 12 and 13)
- The scenario is: given no schedules, when the registrar creates a schedule, then it is saved and can be viewed later.
- It quietly assumes seven things about the request. Each one, when it is false, tests one quality.

| The request is assumed to be | Quality tested when it is false |
|---|---|
| Sent once. | Fault tolerance |
| Well-formed. | Robustness |
| A normal size. | Performance |
| Finished before anything goes wrong, with the server staying up. | Durability |
| The only request happening right now. | Integrity |
| From someone allowed to make it. | Security |
| From the current version of the frontend. | Compatibility |

- The pairing is read from slide 13, which lists the qualities in the same order as the assumptions.

### An NFR scenario (slide 14)
- The broken assumption goes into the scenario, and that scenario is the non-functional requirement.
- Given no schedules, when the registrar creates a schedule and the server restarts, then the schedule is saved and can be viewed later.

### The scenario as a test (slides 15 to 17)
- A test makes the scenario exact.
- The deck's test creates an empty data directory, posts a small schedule to an app built on that directory, builds a second app on the same directory to stand for the restart, and expects a GET for the schedule's id to return 200.
- The second app on the same directory is what makes it a restart: nothing held in memory survives, so only what reached the disk can answer.

### Demo: the same schedule sent twice (slide 18)
- Given no schedules, when the same schedule is sent twice, then there is one schedule.

```ts
it("sending the same request twice creates one schedule", async () => {
	const app = makeApp(await freshDir());
	await request(app).post("/schedules").send(SMALL);
	await request(app).post("/schedules").send(SMALL);
	const res = await request(app).get("/schedules");
	expect(res.body).to.have.length(1);
});
```

- The test fails: the list has two schedules. Each POST creates a new resource, so the server cannot tell a retry from a new request.

## Qualities in tension

### Common tensions (slide 19)
- Qualities compete for the same resources, such as time and the user's attention.

| Tension | Why |
|---|---|
| Security and usability | More checks mean more steps for the user. |
| Performance and security | Encryption and permission checks add work to every request. |
| Durability and privacy | Keep everything, or delete personal data once it is no longer needed. |
| Performance and fairness | A fast, greedy scheduler gives rooms to whoever submits first. |

- Vague requirements rarely conflict. "Fast" and "do not lose work" both sound fine together.
- The tensions show up when the requirements become specific.

### Summary (slide 20)
- To find NFR problems, list what the happy path assumes, then write a scenario that breaks each assumption.
- An NFR needs a clear measure and a clear threshold.
- Stakeholders stay involved. They choose the threshold values and decide which requirement wins when two are in tension.

### What the reader adds
- A good specification is **complete**, **consistent**, **precise** and **concise**.
    - Complete: nothing is left out that stakeholders could read differently.
    - Consistent: no two requirements contradict each other.
    - Precise: natural language is vague and code is not, so the wording must leave no doubt.
    - Concise: more text gives more room for imprecision and inconsistency.
- Beyond functional and non-functional requirements, elicitation also gathers design constraints (regulation, budget, languages), environmental constraints (the systems it must work with) and preferences (a ranking for when requirements conflict).

## Clarifications
- Slide 6 labels "two requests create one schedule" as reliability, and slides 7 to 11 relabel it fault tolerance. Use fault tolerance, the later label and the one slide 13 pairs with "sent once".
- The deck shows the failing demo but not the fix. From lecture 13, the fix is to let the client choose the schedule's id and send a PUT, which is idempotent, so a repeat replaces the same schedule instead of adding a second one.
