# CPSC 310 — Lec 23 (Thu Dec 3) — Course and Finals Review

Deck: [13b-synthesis.pdf](https://ubccpsc.github.io/310/26w1/lectures/). The deck is a whole-course synthesis, so no single reader chapter matches; the [final review page](../09-final-review.md) covers the scope and the [question bank](../02-questions.md) holds the questions. No questions were banked from this lecture because the deck is course logistics and a recap of earlier lectures.

## Learning goals
- Know the final exam's format and coverage.
- See how every topic of the term answers one question: what makes the next change cheap?

## Final exam logistics (slide 2)
- The final is on Friday Dec 18 at noon.
- It is in OSB A.
- It lasts 2.5 hours.
- It is on paper, like the midterm.
- You may bring one hand-written cheat sheet, double-sided.
- It covers all the material in the course.

## One question all term (slides 3 to 5)
### The question at each scale (slide 4)
- The course asked one question all term: **what makes the next change cheap?**
- At the level of classes: can I change one part of my code without breaking another part? This is coupling, cohesion and refactoring.
- At the level of seams: can I check my change without the rest of the system? This is testability, test doubles, DIP and LSP, and test robustness with equivalence class partitioning.
- At the level of modules: can new variation be added without editing existing code? This is design patterns and boundaries.
- At the level of contracts: can I change my side without breaking your side? This is API design, versioning and REST.
- At the level of systems: are we building the right thing, and will it hold up when deployed? This is scenarios, data models, specifications, non-functional requirements and architecture.

### The same arc in the project (slide 5)
- D1 was line-level changes (add a campus, implement aggregation), to feel why change is expensive.
- D2 was seams and interfaces (stronger tests, refactor to an interface, implement IN), so new features stay local.
- D3 was modules and boundaries (facilities split out of Model, geolocation behind IGeoLocator), so each part can be used and tested on its own.
- D4 was contracts: a REST scheduling feature specified and built end to end, so components can be built separately.

## Study tips from the deck (slide 10)
- Focus on topics the midterm did not cover, and on the ones you are unsure about.
- Redo the activities in the lecture_code repo, not just the slides, and look at the answers only after trying.
- Redo the labs.
- Write the cheat sheet; the deck says its value is the review, not the reference.
- Write the practice final (to be announced): print it, time it, then mark it.
- Make up an exam-style question.
