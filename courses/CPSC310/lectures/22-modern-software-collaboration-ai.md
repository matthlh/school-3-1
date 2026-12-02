# CPSC 310 — Lec 22 (Tue Dec 1) — Modern Software Collaboration & AI

Matt was absent, so nothing on this page comes from class. The schedule links this lecture to [13a-collaboration-process.pdf](https://ubccpsc.github.io/310/26w1/lectures/13a-collaboration-process.pdf), but on Dec 1 and Dec 2 that link served the lecture 21 deck ("Designing for Qualities"), so there is no deck for this lecture yet. This page is built from the reader chapter whose title best matches the deck's file name, [Process](https://ubccpsc.github.io/310/textbook/4-modelling/process). Rebuild it from the deck once the right one is posted. See "Lec 22" in the [question bank](../02-questions.md).

## Learning goals
- The deck is not posted, so its goals are unknown.
- From the reader: describe what a software process is for, and compare waterfall, spiral and the agile processes XP, TDD, Scrum and Kanban.

## What a process is for

### Stakeholders and documents
- A software process defines who does what, when and how, so that a project succeeds.
- Its core role is transparency: every stakeholder knows what is asked of them and what to expect from others. That lowers risk.
- Stakeholders include developers, QA, managers, customers, users, operations, support and executives.
- Each has a different background, so the process produces different documents for them: requirements, architecture, design, test plan, deployment plan and more.
- Not every project needs every document. A tiny system's architecture and design documents would be nearly the same.

## Traditional processes

### Waterfall
- Each phase flows into the next, with explicit sign-off from the stakeholders before the next one starts.
- Hand-offs are very clear, and each phase has exit criteria.
- Its main weakness: there is strong resistance to going back. Once the requirements are done, they are fixed.
- Requirements are rarely understood fully at the start, so this is very limiting.
- The value of the system cannot be checked until the whole process has run.

### Spiral
- It came in the 1980s to make waterfall more responsive. Every phase is revisited on each iteration.
- Each turn has four phases.
    1. Planning: gather and analyse requirements.
    2. Risk analysis: find the risks and how to reduce them.
    3. Engineering: build and validate the system.
    4. Evaluation: customers validate it, which shapes the next turn.
- It handles changing requirements better and keeps customers involved.
- Its weakness: risk analysis is heavy, and a turn often lasts over a year, so customer feedback comes late.

## Agile processes

### The agile manifesto
- Agile came in the early 2000s, because teams could not produce software quickly and flexibly.
- The manifesto has four tenets.
    1. Individuals and interactions over processes and tools.
    2. Working software over comprehensive documentation.
    3. Customer collaboration over contract negotiation.
    4. Responding to change over following a plan.
- The aim is less time spent building the wrong thing. The system is always kept buildable, so agile teams can deploy often.

### XP (Extreme Programming)
- The system must always be buildable. Start small, then adapt and refactor, instead of a large design up front.
- Five principles.
    - **Communication**: keep every stakeholder informed of what each decision does to the schedule.
    - **Simplicity**: build the simplest solution first and check it with the customer.
    - **Feedback**: combine feedback from tests, customers and the team.
    - **Courage**: throw away failed experiments. An experiment is a chance to learn, not a sunk cost.
    - **Respect**: never break the build, and write code a future developer can understand.

### TDD (Test-Driven Development)
1. Add a test first. Thinking about tests first leads to controllable and observable code and puts the API signature before the body.
2. Run the tests and check that they fail, so the only failures are the ones you expect.
3. Write the code until the tests pass, and nothing extra. If something were needed, a test would ask for it.
4. Refactor, now that passing tests can confirm nothing broke.
- Strict TDD is rare in practice. Many developers still write test skeletons first.

### Scrum
- Work is split into fixed sprints of one to three weeks. At the end of each sprint the code is shippable: tested, though not complete.
- The **product backlog** is every requirement left to build. The **sprint backlog** is the items chosen for the current sprint.
- Scrum does not prescribe engineering practices. The team chooses them.

| Role | Does |
|---|---|
| Product owner | Defines the features and ranks them by value, mainly at sprint planning. |
| Scrum lead (formerly scrum master) | Runs the process, shields the team from interference and clears blockers. Not the team's manager. |
| Team | Cross-functional, usually 5 to 9 people. |

| Meeting | When | Purpose |
|---|---|---|
| Sprint planning | Before the sprint. | The product owner presents the top user stories. The team estimates them in points and picks what fits. |
| Standup | Daily, 15 minutes or less. | What was done, what is next, what is blocking. |
| Sprint review | After the sprint. | Demonstrate the features to the product owner and check progress on the backlog. |
| Retrospective | After the sprint. | Decide what the team should start, stop and continue doing. |

### Kanban
- A pull-based process aimed at continuous delivery and the flow of work.
- A board has at least four columns: backlog, doing, review and done.
- Instead of fixed sprints, the team sets **WiP (Work in Progress) limits** on the doing and review columns, so work is not left half-finished.
- A feature can ship as soon as it reaches done, without waiting for a sprint to end.
- It shares daily standups and small user stories with Scrum.

## Clarifications
- Lecture 5's red, green, refactor is the same TDD cycle. The reader splits it into four steps: add a test, see it fail, make it pass, refactor.
- The reader's text says Scrum has "three broad ceremonies" and then lists four meetings. Know all four.
- The lecture title mentions AI. Nothing about AI is banked, because there is no deck and the reader chapter does not cover it.
