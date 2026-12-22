# School 3-1: a study system for one UBC term

**Live site:** https://matthlh.github.io/school-3-1/

I built this with Claude Code to run my Sep–Dec 2026 term at UBC (four courses). It turns lectures into quiz
questions, schedules them with spaced repetition, plans each day in Things3, and publishes everything as a website I
studied from on my phone. The term ended in December 2026 and the repo is frozen at the tag `2026W1`.

## What it does
- **Lecture pages and a question bank.** Each lecture becomes a study page and 6–12 questions with a marking key.
  The term ended with 1,419 questions over 80 lecture pages and 8 readings.
- **Spaced review.** A ledger tracks every topic. A scheduler picks what is due, weights it toward the nearest exam,
  and moves each question along a spacing ladder as it is graded.
- **A daily morning check.** A scheduled agent reads Canvas, Piazza, PrairieLearn, Gmail and Things3, reports only
  what changed, and rebuilds the day's plan inside a 6-hour budget.
- **A notes website.** A Vite, React and TypeScript app renders the notes, the question bank and a Review page that
  syncs grades between phone and laptop. Every push to `main` redeploys it.
- **Checks before every deploy.** Python unit tests cover the planner and the quiz scheduler, Node tests cover the
  site, and a parity check confirms the scripts and the site parse every question bank the same way.

## Where things are
| Path | What it holds |
|---|---|
| `notes-app/` | The website (Vite, React, TypeScript). |
| `.claude/skills/` | The agent skills and their Python scripts: morning check, quiz, fetch. |
| `tests/` | Unit tests for the planner, the quiz scheduler and grade sync. |
| `courses/<CODE>/` | Per course: syllabus, topics, question bank, logistics, lectures, readings. |
| `ledger.md` | Review status for every topic, the term calendar and grades. |
| `CLAUDE.md` | The operating rules the agent follows. |
| `STUDY-SYSTEM.md`, `PREP.md` | Why the process is shaped this way, and the exam-prep routine. |

## Courses
| Dir | Course |
|---|---|
| `courses/STAT251/` | Introductory Probability and Statistics |
| `courses/CPSC310/` | Introduction to Software Engineering |
| `courses/ASIA250/` | Introduction to Buddhism (online, asynchronous) |
| `courses/PHIL385/` | Existentialism (Kierkegaard) |

## Run it locally
```bash
cd notes-app && npm ci && npm run dev
```

```bash
python3 -B -m unittest discover -s tests
```

## Commands (what I said to the agent during the term)
| Say | I do |
|---|---|
| `log CPSC310 lec 7` | file your notes, extract questions, schedule them |
| `quiz me` | mixed revision across everything due, weighted to what you've missed and to the nearest exam (`/quiz-me`) |
| `quiz me on STAT251` | scoped to one course; `quick quiz` = 5 questions. How sure you are (1–3) is optional; each answer is saved the moment it is graded, so you can stop any time; a miss comes back later in the session as a variant |
| `STAT sprint` | 10 short STAT 251 questions in 3 minutes: name the method and write the first setup line only (`quiz_pick.py --sprint`) |
| `grade my deck` / `1 O 2 ~ 3 X` | Records the transit deck now. Tick each answer's key points on the deck page (the ticks set the grade); every tap is saved there, and the next morning check records whatever you graded, even a half-finished deck. Pasted grades work for any quiz session too. |
| `took 45m on <to-do>` | answers the brief's Time check (`things_plan.py --actual`); after 5 answers per estimate tag, estimates scale to your real times |
| `is FSRS better yet` | checks whether FSRS predicts your misses better than the current spacing rules (`fsrs_shadow.py`); it changes nothing |
| `what's due?` | read the ledger, list due/overdue topics |
| `how am I doing` | weakest topics, what needs more questions, exam countdown |
| `/morning-check` / `what's new` | sweep Things3, Canvas (+grades), PrairieLearn, Piazza, Gmail; rebuild today's Things3 plan; brief |
| `plan my day` | just the Things3 rebuild: fit today into 6 h by priority, roll the rest to tomorrow (`things_plan.py`) |
| `week ahead` | Sunday view: every hard date in the next 14 days, unlogged lectures, is the Saturday flex block needed |
| `plan my week` | place next week's work on days by deadline and rhythm, keep hand-set days that fit, flag over-budget days (`things_plan.py --week`, or `--week --next-week` mid-week; runs itself on Sundays) |
| `term status` | unlogged lectures + exam countdown (`scripts/term.py`) |
| `mock exam CPSC310` | full timed practice exam from your bank |
| `gap check PHIL385` | syllabus topics with no notes against them |
