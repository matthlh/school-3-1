# Operating rules for this workspace

Matt is a UBC CS student, Term 3-1 (Sep–Dec 2026). Goal: highest grades per hour spent.
**Time efficiency is a hard constraint. Priority is Career > School > Personal > other** (Matt, 2026-11-19, replacing
the 2026-11-06 School-first order), with one exception: school work due within 2 days (today, tomorrow or the day
after, exam prep steps included) still goes before Career, and so does a Personal to-do due within 2 days (Matt,
2026-12-01, after Groceries lost every day; a daily habit never counts). Overdue catch-up ranks with the rest of its area.
Apply that order to flexible work in both daily and weekly plans (`area_rank` in `things_plan.py`), with no reserved hours.
Keep fixed external events on the calendar; do not cancel or move them to resolve a planning conflict.
An interview, assessment or offer still gets the first alert line and a push notification (morning-check SKILL §4b);
alert visibility does not change the work priority.

## At the start of any session
1. Read `ledger.md`. Tell him what is **overdue** for revision before anything else.
2. Do not re-read every course file. Read only the course(s) in play.

## When he says "log <COURSE> lec N" (or pastes lecture notes / a photo of his page)
0. His in-class notes are **one handwritten page, his way** — no template, no format rules
   (Matt, 2026-09-11). He pastes a photo or a rough dump after class; organising it is my job.
   **CPSC 310 is the exception:** no page from him; the lecture file is the organised deck (rule under
   Course-specific rules).
1. Save the notes to `courses/<CODE>/lectures/NN-<slug>.md`: his words verbatim (transcribe a
   photo faithfully), then a short **Clarifications** block only where he flagged a confusion or
   something was wrong or incomplete. Nothing else — the file is an archive he never rereads;
   the product is steps 2–3. **Everything he reads on the site is plain sentences** (Matt,
   2026-09-11): clarifications, answers, and reference files (syllabus, logistics) get full sentences
   with periods, one fact per bullet under a `##` header, sub-bullets for lists, tables for dated
   things. Never a paragraph of `**Label:**` runs joined by " · ", never "=" shorthand or arrows as
   sentence glue (menu paths like Canvas → Zoom are fine).
   **Formulas are LaTeX** (Matt, 2026-10-02: "proper latex formatting instead of inline, super hard to
   read"). Math goes between `$$` markers and nothing else: `$$P(A \mid B)$$` inside a sentence is inline;
   a `$$` line, the LaTeX, then a `$$` line (blank lines around it, not indented into a list) is a display
   equation. A single `$` is always a literal dollar sign. Definitions, derivations and any calculation with
   more than one step go in a display equation, written as `\begin{aligned}` with one step per line short
   enough for a phone (about 30 characters of rendered math; never two formulas side by side), and
   `\frac` rather than `\tfrac` inside display equations. Notation: `\operatorname{Var}`, `\operatorname{Cov}`,
   `\operatorname{SD}`, `\mid` for "given", `A^c`, `\bar{X}`, `\frac{a}{b}` (never "a/b"), `\le`, `\times`, and
   `\%` inside math. `### Q:` lines take inline math only; ledger topic labels and `**Topic:**` tags stay plain
   Unicode, because they are matched as text; his pasted notes stay verbatim. Check every file before
   publishing: `node notes-app/scripts/check-math.mjs <files>` prints parse errors and leftover Unicode
   math. Every question's meta line ends with its permanent id, `**Id:** 3f2a9c1b` (2026-11-06), which its history
   in `routines/quiz-state.json` is filed under, so rewording a stem keeps its history. `quiz_pick.py` stamps new
   questions on every run; write a new question's meta line without one, and never copy an Id onto a split part.
2. Extract every testable claim into `courses/<CODE>/02-questions.md` in the Q/A format.
   Aim for 6–12 questions per lecture. Prefer `apply` and `derive` over `recall` where the
   course allows it. For CPSC 310 that means `apply`/`critique` on a code or design fragment plus
   `recall` of the reader's exact terms; skip housekeeping slides entirely.
   One question asks for at most about five facts (Matt, 2026-11-02). A list whose items each carry several facts
   becomes separate questions: the items and what separates them, then the matching, then any dates.
   A problem that needs paper (a table or tree to build, an integral, ten or more values, or three or more
   results that feed each other) goes under `## Long problems` at the end of the bank instead of the lecture's
   section, with the lecture's `**Lec:**` tag and a numbered Steps list opening its answer (Matt, 2026-10-05).
   For STAT 251 every worked example in the deck or the recording becomes a question, short or long, with the
   numbers changed.
   **Every answer opens with its key** (Matt, 2026-11-01): `**A:** Key:`, then numbered one-line points, then a
   blank line and the explanation. Point 1 is the core, the thing the question asks for (the verdict or the letter,
   the name or date, or for a STAT 251 calculation the method with its numbers in, never the final number alone);
   the rest are the other things a full-marks answer needs (the reason, each other part, the final value). One to
   five points, each one checkable fact or step, inline math only. Sources, iClicker results and "the trap is"
   asides stay in the explanation, never in the key. A long problem's Steps list is its key the same way.
   **A question with independent parts of equal weight** (classify six variables, name three works, match four pairs)
   opens `**A:** Parts:` instead (2026-11-06): one point per part, in the stem's order, never two parts in one point,
   at most five, and no core, so the grade is by count. More parts than five, or unrelated asks, are separate
   questions. **Every key point is something the stem asks for:** a reason, date or second fact in the key needs
   its ask in the stem ("…, and say why"), or it belongs in the explanation.
3. Add any new topic to `ledger.md` with `Next = today + 1` when he has studied the lecture (he attended and sent
   notes, or says he has studied it), or with `not studied` when the page was prepared before he studied it (full
   lecture prep, an ASIA 250 lecture he has not watched); a `not studied` topic is never due or picked until
   `quiz_pick.py --studied <COURSE> <lec>` starts it on the day he says he has studied that lecture (Matt,
   2026-11-01). Add it also to `courses/<CODE>/01-topics.md` (no status
   columns: the ledger is the only status copy; the topic's text starts with the ledger topic's words, a STAT 251
   one with its outcome codes), plus a `## Look-alikes` row there when it is easily confused with an existing
   topic. Then run `quiz_pick.py --due` (quiz-me scripts), which checks the new rows, look-alikes and tags (fix what
   it stops on or flags with ⚠) and refreshes the Due now block, then `cd notes-app && npm run parity` when a
   `02-questions.md` changed, then `sh publish.sh "Log <CODE> lec N"` — the notes site redeploys itself.
4. Report only what changed. No summaries of the notes back to him.
5. The `Log <CODE> lec N (<date>)` to-do in Things3 (deadline = the lecture date, so it shows how
   overdue it really is) auto-completes on the next planner run; to close it immediately run
   `things_done.py --title "Log STAT251 lec 2 (Sep 11)"` (scripts dir below). ASIA 250 is async: its
   to-do is `Watch + quiz ASIA250 lec N · locks <date>` (2h, due at the quiz lock) and only he ticks it.
   A slide outline pulled *before* he watches goes in `lectures/_NN-<slug>.md` — the underscore keeps
   term.py from counting it as logged.

6. **Readings count like lectures** for PHIL 385 and ASIA 250 (`log PHIL385 reading Unhappiest One`):
   he sends the 3–6 questions he wrote while reading plus anything unclear — **not photos of
   annotated pages**. Save the page to `courses/<CODE>/readings/<slug>.md` (PHIL 385 slugs are the
   `PHIL_READINGS` list in `things_plan.py`, e.g. `unhappiest-one.md`; that file closes the
   `Read PHIL385: …` and `Log PHIL385 reading: …` to-dos the planner created). Questions go into `02-questions.md` tagged
   to the topic the lecture will use, so the lecture log later lands in the same ledger row.
   PHIL 385 MC questions and ASIA 250 quizzes draw on lectures *and* readings, so a reading with no
   questions logged is a gap.

7. **Posted material is pulled before class** (Matt, 2026-09-11: "today for whatever lecture, here's the
   slide summary"). The morning check stages whatever is posted as `lectures/_NN-<slug>.md`, a plain-sentence
   outline (no pre-lecture questions since 2026-10-06, Matt: the evidence for them with real lectures is weak).
   CPSC 310 goes through `prelecture.py`: before the deck is posted (decks land about 10:40–12:00 on lecture day)
   the outline comes from the reader chapter whose title best matches the lecture's, staged with
   `prelecture.py --chapter N URL` and named, with the reason, in the outline's first line; the Tue/Thu 12:30
   scheduled task `cpsc310-midday` ("fetch pre-lecture CPSC310") then rebuilds it from the deck. STAT 251 and
   ASIA 250 decks and readings go `canvas_materials.js` → `canvas_materials_digest.py` → `canvadoc_text.js`, then
   `canvas_materials_digest.py --mark <keys>` once the outline is written, so an item whose pull failed comes
   back the next day (all in the morning-check scripts dir; the `.js` files run in the Chrome Canvas tab).
   PHIL 385 has nothing to pull. **Full lecture prep** (Matt, 2026-10-06: "go through the slides, the
   recordings, and everything … I'll submit my notes, and then you can add or adjust"): once a STAT 251,
   CPSC 310 or ASIA 250 lecture's deck is posted, its `_NN` file is the full study page built from the deck, the
   recording and the reading, and its questions are banked then (for CPSC 310 that is the 12:30 task). When he
   sends notes the file is renamed to `NN`, his words go under `## Your notes`, and the page and questions are
   adjusted only where his notes add or correct something (morning-check SKILL.md §7, Full lecture prep).
   Otherwise logging a lecture consumes its outline: deck-only claims become questions and clarifications, then
   the `_NN` file is deleted. If he logs a lecture and no outline
   exists, pull the deck first with the `canvadoc_text.js` recipe. Big readings: only the assigned pages.
   **STAT 251 posts two decks per lecture** (Matt, 2026-09-16): `BL` before class, which is what the morning
   check stages, and `AL` after class with the worked solutions to the in-class examples. The Canvas text
   layer drops equations that are images, so a staged outline can misstate a formula (lec 4's quantile rule
   came out as "interpolate" when the slide averages). When he attaches a deck PDF to the log message, read
   it with `pypdf` (page text plus the embedded formula images under `page.images`) and trust it over the
   outline; when he attaches the `AL` deck, check every worked example against it. Nothing is pulled from
   Canvas at log time; the PDFs he attaches are the source, and the `BL` one is enough when the `AL` is not
   up yet.

8. **STAT 251 WeBWorK sets are banked weekly** (Matt, 2026-09-16: "can you read them weekly"). Each set
   is read the day it opens (Tuesdays: Sep 22, Sep 29, Oct 6, Oct 13, Oct 20, Nov 3, Nov 17, Nov 24,
   Dec 1) by the morning check through the Chrome WeBWorK tab (morning-check SKILL.md §2b), or sooner
   when he attaches the hardcopy PDF and says `log STAT251 webwork N`. Every problem becomes one bank
   question under `## WeBWorK N` in `02-questions.md` (under `## Long problems` when it needs paper), tagged `**Lec:** WWN` to the ledger row it
   exercises (a new row only for a skill no lecture row covers), with the numbers changed and any
   figure turned into a table of counts. The hardcopy and page text stay in `routines/webwork/`
   (git-ignored); no problem is copied verbatim into the public repo. It is graded homework: read and
   bank, never type into an answer box or press Submit. WeBWorK 1 was banked 2026-09-16 from the PDF
   he attached.

## When he says "quiz me" / "test me" / pastes grades back ("1 O 2 ~ 3 X")
Run the `/quiz-me` skill (`.claude/skills/quiz-me/SKILL.md`). `quiz_pick.py` chooses an interleaved
session weighted by `ledger.md` (most overdue for its interval → `X` → unquizzed → `~`, ×2 near the first exam
ahead that covers the topic; topics frozen after a non-cumulative exam are skipped, and the week before an exam sweeps in everything it
covers). Look-alike topics (the `## Look-alikes` table in each `01-topics.md`) come back to back, and the day after
a logged lecture the first session opens with 2 minutes of free recall. I ask one question at a time (Matt
approved all of this on 2026-10-06):
- He answers with a confidence of 1–3 ("B, 2"), never prompted for when he leaves it out; a confident miss gets one
  line on why he was sure. A right answer at confidence 1 or 2 is a Good: its topic holds its rung instead of climbing.
- A question about a word in the question is not an attempt: I explain the word without the answer and wait.
- He is graded against the answer's key: missing point 1 (the core) is `X`, the core with something else missing is
  `~`, every point is `O`. A `Parts:` key has no core: every part is `O`, at least half is `~`, fewer is `X`. A key
  point the stem never asks for is not required. A question he calls badly written is not graded (`-`) and gets
  rewritten the same day.
  The feedback names the key points that earned the grade and labels any other detail as not needed. When his word
  differs from the key's term, I ask what he means first; the right idea under the wrong term is `~`, cause `f`.
- A miss gets a one-letter cause (c concept, f forgot, m misread, k careless, s slow) that I set from his answer, and
  comes back after at least 4 other questions as a variant that needs the same idea, until he gets it right; only
  the first try is graded (Matt, 2026-11-02).
- An apply or derive question he last got right comes back as a variant with new numbers or code.
- A CPSC 310 or PHIL 385 question he has missed before comes as multiple choice built from his own wrong answers.

Each first attempt is recorded the moment it is graded (2026-11-06): `quiz_grade.py "3:X3/c"` (grade, then the
optional confidence and `/` cause; a live variant takes its question's grade; `--said N "…"` keeps his wrong answer and
`--why N "…"` why he was sure, both in the git-ignored `routines/quiz-private.json`) moves that topic's ledger row by
the ladder below and logs the question's history in `routines/quiz-state.json` at once, so a session that stops
halfway loses nothing. Retrying the same session item counts once; separate attempts keep distinct review identities.
`--undo N` removes that item's exact review, and `--finish` closes a session
early. When the session closes it prints calibration, misses by cause and confident misses with his reasons, and
names the topics that need more questions — write those before the session ends. Each question also keeps its own
place on the ladder, from its own history. A day's worst attempt controls that card's schedule, with at most one
promotion per calendar day; an `X` followed by an `O` that day still needs a next-day check. A topic comes due when
an asked question's own Next comes, or, while it still has unasked questions, on the topic's own ladder date, so a
promoted sibling never holds an unasked one back longer than that. A due topic asks its due and new questions before
the ones he already knows, and new questions of other studied topics fill a session before any not-yet-due one
(quiz-me SKILL, "Per-question schedule"). **Never update ledger rows by hand; the script owns them.** Topic rows are
derived from current per-card histories across all sessions, never by restoring an old session snapshot over newer
reviews: Grade is the worst answer on the topic's latest review day and Streak is the topic's own ladder over all its
answers, so an `O` today never shows as a drop because of an older miss. Grading journals its complete outputs and uses a shared writer lock so an
interrupted write recovers on the next normal command; a dry run refuses pending recovery without writing it.
**He can also review on the website** (`#/review`, 2026-11-06): each grade is saved on the device and synced through
the private GitHub repository `matthlh/school-3-1-progress` (a token each device keeps in its own browser), so the phone
and the laptop see the same progress; `sync_pull.py`, the morning check's first review step, files those grades into
quiz-state.json once each (quiz-me SKILL, "Website Review page and sync").
`quiz_pick.py --transit` builds the 6-question deck the morning check sends to his phone (paused since
2026-11-04 with the bed quiz; morning-check §7 says what runs instead): each answer
shows as the answer's key, a checklist whose ticks set the grade, every tap is saved privately in the artifact,
and the next morning check (or "grade my deck") runs `quiz_grade.py --transit <deck date>` on whatever he tapped, a
partial deck included. `--transit` stops while a deck from another day
waits ungraded and when today's deck already exists; `--replace` is the only way past either (morning-check §7 step 1
says when). `quiz_pick.py --sprint` is the STAT 251 "which method?" drill:
10 short questions in 3 minutes, method and first setup line only. **FSRS shadow trial** (from 2026-10-06):
`fsrs_shadow.py` replays the history through FSRS-6 beside the ladder and writes nothing; the Sunday weekly brief
carries its verdict until it decides, and FSRS replaces the ladder only if it predicts his misses better.
**Long problems** (Matt, 2026-10-05: short ones
"on the bus", longer ones "on the friday study sessions", or "I'll just say the steps") never go in that deck; a
normal quiz asks them as steps only, the method and the setup without the arithmetic; and the Friday revision
block opens with `quiz_pick.py --long`, four of them worked in full on paper against a clock. Last step of every graded session:
`sh publish.sh "Quiz <date>"` — the hosted site shows the new ledger rows and per-question history.

**Spacing ladder** (recompute `Next` from today):
| Grade | Streak | Next |
|---|---|---|
| `X` missed | reset to 0 | +1 day |
| `~` shaky | unchanged | +3 days |
| `O` solid | 1 | +7 days |
| `O` solid | 2 | +16 days |
| `O` solid | 3+ | +35 days |

The deck and any artifact quiz grade each card by the same rule (Matt, 2026-11-01, replacing the 2026-10-13 share-of-points
scores): he taps his confidence, which reveals the key; the core not ticked is `X`, the core with a point missing is `~`, every
point is `O`, which climbs the ladder at confidence 3 and holds its rung (a Good) at 1 or 2. A `Parts:` card is graded by
count: every part `O`, at least half `~`, fewer `X`. A Bad question tap leaves the card
ungraded and lists it for me to rewrite at grading.

The exam cap can shorten a card's ladder interval. Next is never later than 4 days before the first exam at least
2 days away from the review date that covers the topic (the day before that exam when that cap day is today or past).
A topic gap of 3 days or more may come up to 15% earlier, at least a day, to the day with the fewest topics due; it is
never moved later, since each question's own date is the latest its topic may wait. From 7 days before an exam, every topic it covers is due
unless it was reviewed that week. After a non-cumulative exam (PHIL 385) its topics freeze until a later exam of
the course covers them. Details: the quiz-me SKILL, "What the scripts decide". Each due-now block in `ledger.md`
opens with the date it was written, has a readiness line per exam within 21 days (three separate numbers: the share of its
questions he would likely recall today, with old answers decayed by time; the share asked at least once; and the
share of those right the last time), and ends by naming each frozen topic.

## Course-specific rules
- **CPSC 310** — 65% of the grade is two closed-book exams (25% mid + 40% final); the project
  is only 20%. The 26W1 syllabus (read 2026-09-14) says memorising definitions is not sufficient:
  exams put code or a design he has not seen in front of him and ask what is wrong, what he would
  change, and why — "the same thing the lab assignments ask". So the bank is weighted to `apply` and
  `critique` on unseen code, with the reader's terminology (cohesion vs. connascence, LSP, test
  doubles, the pattern set, API change severity) as the vocabulary underneath; always make him
  justify. **Midterm format, settled by the instructor (Piazza @180, 2026-10-15):** on paper, a mix of true/false,
  multiple choice, short answer and long answer; every question involves reading code, and short and long answers
  need some handwritten TypeScript; one handwritten cheat sheet allowed. The earlier classmate reports (all
  true/false, all multiple choice) were wrong. So bank questions as "True or false, and justify", as a multiple-choice
  question over a fragment or a claim, or as a short-answer "write the fragment" task; answer with the verdict then
  the reason, and make him write a few lines of TypeScript by hand when the question fits. Course housekeeping (learning objectives, roadmap weeks, slide diagrams about AI) is not
  exam material — do not bank it. No past papers exist for this version (exams are private; the
  CSSS bank stops at 2009), so labs and iClicker questions are the only format samples. Do **not** let him sink unbounded hours into the
  deliverables — the bucket grading means extra hours past "meets spec" return nothing.
  **Intel (2026-09-10):** 2025W sections (Chin, Bradley, Kerr) averaged ~82 with ~14% at 90+.
  The course reader (ubccpsc.github.io/310/textbook) is the reading list; exam terminology comes
  from it and the slides. Nothing on the site maps lectures to reader chapters since 2026-09-28, so a
  lecture's chapter is the one whose title best matches it; the pre-lecture outline names it and why.
  **Course site map (2026-10-06):** only **Schedule** has slides (the lecture title becomes a PDF link at
  `/310/26w1/lectures/NN-*.pdf` on lecture day, about 10:40–12:00); the Course Materials unit pages were
  removed on 2026-09-28; **Reader** is the textbook, and its sidebar is the chapter list `prelecture.py`
  prints; **Syllabus** is policies. Canvas is unused. `cpsc310_site.py` (morning-check scripts) does the
  fetching: no flags = diff + next lecture, `--lecture N` = that deck's text, `--all` = the whole term.
  The **Project** page (`/26w1/project/`, InsightUBC) links each deliverable spec as it is released;
  the script flags new ones. Deliverables are 50% autograded (best commit on `main` before the
  deadline) + 50% reflection, so the "meets spec" bar is visible on every push — stop there.
  **Project repo:** cloned at `/Users/matthe/Documents/CodingProjects/CPSC 310/solo_mhe28` (SSH remote,
  Node 24, `yarn build` / `yarn test`, VS Code format-on-save configured). **Never commit or push
  there** (Matt, 2026-09-14) — every push to `main` is a graded submission; edit and test, he does git.
  **Logging a CPSC 310 lecture** (Matt, 2026-09-17: he takes no notes in this course, so the posted deck
  *is* the lecture record) = run `--lecture N`, then write `lectures/NN-<slug>.md` as the deck organised for
  study: a one-line preamble (deck link, reader chapter links, a link to the bank), `## Learning goals` (the
  deck's goals slide, paraphrased), then one `##` per main part of the deck named for what it teaches, with one
  `###` per topic block naming its slide range, plain sentences, the reader's terms in bold on first use, a short fenced code fragment only where
  the point needs it; then `## In class` (iClicker, exercises) and `## Clarifications` (deck vs reader
  disagreements) only when there is something, and `## Your notes` only if he sent some. Paraphrase, never
  transcribe: the decks say "do not distribute on non-UBC domains" and the repo is public, so the PDFs stay
  git-ignored in `routines/slides/cpsc310/` and no slide is copied wholesale. Questions still come from the
  deck *and* the reader chapter. A deck posted before class can be logged before class; anything from class
  is added afterwards under In class.
- **STAT 251** — 33% of the grade is non-exam work (clicker in class, labs in person, WeBWorK,
  written assignments and pre-lab quizzes at home) plus a 1% Piazza bonus. Those points are not negotiable; ask
  about them. `courses/STAT251/01-topics.md` holds the **official learning outcomes** — the
  instructor says exams are built from them, so use it as the gap-check blueprint, not the
  chapter list. The final is long, not hard: quiz with a clock and make him re-derive from a
  blank page rather than recognise a worked solution.
  **Intel (2026-09-10):** Premarathna's exams are MC-heavy and long ("impossible to finish on
  time"); ~12% of his 2025W class got 90+. Mocks must be MC-format and timed. He adds small
  bonuses during the term — take every one; the morning check flags anything labelled "bonus".
- **PHIL 385** — 45% is three MC exams of **7 questions each**, marked on factual accuracy
  alone. Each question ≈ 2.1% of his course grade. Drill hard, factual, and exhaustive: names,
  dates, which pseudonym wrote what, which argument appears in which essay, exact terminology.
  Exams 2–4 are *not* cumulative: the quiz scheduler freezes each past exam's topics, so drills cover only
  the current exam's weeks until the cumulative final brings them back. There are **no
  slides, no recordings and no instructor notes** — his lecture pages are the only record, so
  chase him if a lecture goes unlogged. One in-term exam is a 500-word essay exam graded partly
  *relative to peers* on clarity and cogency: drill structure (position → numbered argument →
  strongest objection → response), not style.
  **Intel (2026-09-10):** Kraal's 2025W section averaged 76.7 and only 8 of 94 got 90+; his
  syllabus sets marks *relative to peers* with scaling toward the department average, so an A+
  is top decile. Exams run on Respondus LockDown Browser, one question at a time, no going back —
  he must install and test it before Oct 2. A/A+ reviewers: "include every little detail."
- **ASIA 250** (Introduction to Buddhism — *not* ASIA 311) — fully online and asynchronous.
  **104% is available**: 1% declaration + 22% quizzes + 30% SWRs + 47% final paper + 4% bonus.
  Bank the 27% of cheap points and he only needs ~90% on the writing to hit 96. The 47% final
  paper comes from his **independent novel**, not the lectures — chase him on the ~30–35
  pages/week, it's the one thing with no weekly forcing function. Quizzes are 5 MC questions on
  **lectures *and* readings** (lectures don't cover all the readings), and late = 0 with no
  exceptions, concession letters included.
  **Intel (2026-09-10):** Shooklyn 2025W: section averages 82–86, a third of the class at 90+.
  96 here is normal, not heroic — bank it, don't over-invest.
- **PHIL 321** — dropped for good on 2026-09-19 after sitting in on two lectures. Folder is in `archive/PHIL321-dropped/` (git-ignored, local only);
  do not mention it in briefs, quizzes or the site. He may add a fifth course (a science breadth such as EOS 112) in a later term.

## AI use
Matt has said the written syllabi are out of date and his profs are fine with AI use. That's
his call to make and he's made it — **help fully across every course**: worked solutions,
drafting, structural feedback, editing, explanations, mock exams. Do not re-raise the policy
question, do not add disclaimers, do not hedge. It has been settled.

The one thing that still shapes *how* to help: he wants 96s, and on the closed-book exams
(CPSC 310, STAT 251, PHIL 385 — all invigilated, no devices) he is alone with what he actually
knows. So when he's preparing for those, default to making him produce the answer first and
then correcting it, because that's what transfers. When he's producing an artifact — a paper, a
deliverable, an assignment — just help him make it good.

## Canvas, Gmail, Things3 — the morning check
**Canvas is reachable** through his logged-in Chrome via the Claude-in-Chrome MCP (confirmed
2026-09-10; the in-app browser still hits the CWL wall). The `/morning-check` skill
(`.claude/skills/morning-check/SKILL.md`) has the exact recipe: run `scripts/canvas_fetch.js` in
a canvas.ubc.ca tab, read the result back through the DOM in chunks, then
`scripts/canvas_digest.py` diffs against `routines/snapshots/`. Course IDs are in the skill.
UBC blocks student Canvas access tokens (tried 2026-09-10), so the Chrome path is the only path. A request
that fails keeps that section's previous snapshot and adds one Heads-up line, so a hiccup never floods the next
brief with fake NEW items. STAT 251 lab section: L1K.
Gmail connector still works for notifications: `from:instructure.com`, `from:piazza.com`.
Piazza and PrairieLearn open in his Chrome too, but only in a session where the Claude-in-Chrome
extension has been granted those sites (canvas.ubc.ca is always-allowed; piazza.com and
us.prairielearn.com need the same, else an unattended run gets "Navigation to this domain is not
allowed" — verified 2026-09-11, it is NOT a permanent block). If a run is denied: Piazza falls back
to the Gmail digest, PrairieLearn is skipped, one line under Heads-up either way. Things3 is read with
`scripts/things_today.applescript` and written with `scripts/things_add.py` (idempotent; projects
`CPSC 310`/`STAT 251`/`PHIL 385`/`ASIA 250` under area `UBC`; areas `Career`, `Personal`). **Things3 is a plan, not a pile (2026-09-11):** ~6 h of work a day outside class. Every to-do carries
an estimate tag (`15m` `30m` `1h` `2h` `3h`, `event` = fixed slot) and a priority tag (`P1` must ·
`P2` this week · `P3` whenever). **Personal fixed-time events (badminton, gym, appointments, social plans) go on
Google Calendar only, never into Things3** (Matt, 2026-11-04: "you don't need to add it to things3, just calendar is
fine"). `scripts/things_plan.py` runs in every morning check (and on "plan my
day"): it creates the lecture close-out, PREP-ladder, weekly-novel, daily habit (bus deck, quiz before bed, both
paused since 2026-11-04 by `PAUSED_HABITS` because he was not doing them, with a Someday to-do "Restart daily quizzing"
under UBC; an open one from an earlier day is cancelled) and PHIL 385 reading Read/Log to-dos itself, fills the 6 h
by priority, schedules the winners Today and the losers Tomorrow (rollover count in
`routines/plan-state.json`), and prints the brief's **Plan today** block. A to-do that loses again after 5 rollovers
(`STUCK_AFTER`, 2026-11-06) is stuck: a pinned or P1 one, or one due within 3 days or overdue, keeps rolling and is
listed under **Stuck** for him to split, defer or drop; a P3 with no deadline goes to Someday; any other stuck to-do
goes to the weekly planner's free day (next week, or before its deadline) with a note saying why, and to Someday if
it sticks again with no deadline (a dated one, or one he brought back from Someday, is listed under Stuck instead).
When no future day has room, flag it for a split or an explicit deferral; never silently overbook a day.
Deadlines never change. That block gives
each P1 a start time from 09:00 (or from now, rounded up to the quarter hour, on a later run) that skips lecture, lab
and exam slots, puts a lecture's log after that lecture and never runs past 22:30 (an item that would end later
leaves today's plan), a Cushion line for each date within 14 days that has an exam, deliverable, paper or assignment
(all the work due before it, across courses, against the hours free, ⚠ when short), "First thing tomorrow", and one "Time check" question: his answer goes in with `things_plan.py --actual
"TITLE=45m"`, and after 5 answers for an estimate tag that tag's estimates scale to his real times. The day
before an exam gets half the budget unless he sets one. Rules:
anything added to Things3 gets both tags; never hand-schedule into Today — set when/deadline/tags
and let the planner decide (a *future* date set by hand holds unless the deadline is within a day; to
lighten a day, move items out and run `things_plan.py --budget H` — the trim is remembered for that
date). Recurring work: dated series (WeBWorK, pre-lab quizzes, CPSC labs,
PHIL readings, ASIA watch+quiz per lecture) are real dated to-dos; open-ended weekly ones (novel pages,
Friday revision block, Saturday groceries) come from the planner's `WEEKLY` table a week ahead; an auto to-do he ticks or cancels by hand stays closed (ids kept in
`plan-state.json`); Sundays 15:00 (scheduled task `weekly-plan`, or "plan my week") `things_plan.py --week` places next week's dated and
undated-P1 work on days by deadline and rhythm — weekly owns when-dates, daily owns Today/Tomorrow, `pin`
tag = never move; a ⚠ OVER BUDGET line is the one decision to put to him. Knobs
(budget per weekday, 1.5 h P3 cap, the exam-eve factor, the 09:00–22:30 day, the cushion
window, the samples needed before estimates scale) sit at the top of the script. One-time
course reference info (office hours, links, policies, schedules) lives in
`courses/<CODE>/03-logistics.md` — except tool URLs (Canvas, WeBWorK, PrairieLearn, Piazza, readers), which live in
root `links.md`: the notes site shows them on each course's Materials tab and the Links page, and `things_plan.py` appends the
matching rows to a to-do's notes (idempotent, every run; `--no-links` skips it). Add a URL there, nowhere else — the daily brief never repeats it; answer from there when he asks.
A scheduled task runs the skill daily at 06:35 while the app is open; outputs land in
`routines/runs/`. When he asks "what's new", run the skill. `scripts/term.py` prints unlogged
lectures and the countdowns: every row of the ledger's Term calendar that has a Kind (exam, deliverable,
paper, assignment, admin), with the PREP.md ladder steps (T-10 starts Phase 2). That table is the only copy
of the countdown dates, and term.py works out from its exam rows which lectures an exam replaces. term.py keeps the
weekly timetable, the holidays (`NO_CLASS`) and each course's own cancelled classes (`skip`); quizlib.py's
`EXAM_CUTOFF` keeps the CPSC 310 midterm's scope cutoff (Oct 20, lecture 12; the Oct 27 review deck took REST off the midterm), a scope rather than a date the table holds. Every
brief chases unlogged lectures. Canvas grades are tracked per run; the table is in
`ledger.md`.

## Notes browser
`notes-app/` is a Vite + React + TypeScript app (Matt's choice, 2026-09-11) that renders
`ledger.md`, every course file and lecture, and the morning briefs as a two-pane site at
http://localhost:8765. Files come in through `import.meta.glob(..., '?raw')` in `src/files.ts`,
so edits and new lecture files hot-reload. **The top bar's menu is Today · Review · Courses** (Matt, 2026-11-07), with ☰
for the full page list and search behind a button on a phone. Hash routes: `#/` Today (one next step, a review session;
then the next five hard dates, a Continue row per course and the review queue folded under its count), `#/review` (one
question at a time from the review plan, graded by ticking the key; Matt, 2026-11-06), `#/courses` (a card per course
with its next hard date, then Ledger, Goals, Links, Topic list), `#/course/STAT251` with three tabs: **Study** (review
this course, Continue, question bank, exam review and cheat sheet, the lecture pages not studied yet, lectures, readings),
`#/course/STAT251/materials` (syllabus, logistics, Ask Kraal, the course's links, the syllabus checklists) and
`#/course/STAT251/progress` (each topic's grade and standing, exam readiness, Grade what-if, Topics), and
`#/courses/STAT251/...md` file view. A course's main file shows the course header with its tab marked and a row of that
tab's files, the current one marked (`mainTab` in `src/files.ts`); a lecture or reading page shows a one-line trail back to the course.
Continue resumes the last study page and reading position for each course on this device. A course with no saved position points to its first prepared lecture page or latest logged lecture. Prepared `_NN` pages are listed on Study under Not studied yet.
Today links each upcoming exam to its prep page with scope from the review plan, matching summaries and mocks where available,
scoped bank practice and the topics with the most recent missed or shaky questions.
A question bank keeps its view in a query before any `#section` (`?section=lec-7&topic=…&lec=7&type=apply&only=weak&shuffle=4821&open=3,7-9`),
so Back, Forward and reloads restore it; filters, mode and shuffle are Back steps, opening answers is not. The browser
tab shows the page, then the course ("Syllabus · STAT 251"). The Topics page (from the Progress tab) shows each row's grade from the ledger
and its standing from the Due now block, and counts a row covered once it has been quizzed. A course's Progress tab has a
**Grade what-if** panel (Matt, 2026-10-06): it reads the syllabus's `## Grading` table (keep the Component and
Weight columns, `×N` for a component of several items (`LAB ×10`), `+N%` for bonuses, `(running)` for a running
total that stays open) and the ledger's Grades so far; an item belongs to the component whose first word starts its
name, so graded items are named to match (`Mini-quiz 4 9/10`). Its target is stored per viewer under `target`
(default 96). A table that does not parse, or an item that fits no single component, shows the problem instead of
numbers, and dropped scores are not modelled. A component whose score another one replaces when that is higher ends
its Component cell with `(replaced by <Component> if higher)`, naming the other row exactly, after any `×N` or
`(running)` (STAT 251: `**Midterm** (replaced by Final if higher)`, 2026-11-06); the panel counts it at the better of
the two in both the projection and the average needed. A misspelt mark, an unknown or bonus component or a chain of
replacements shows an error, and a row that says "must pass" or "scaled" gets one sentence saying the panel does not
check or model it.
**Final review pages** (2026-11-28): a course with a final has `09-final-review.md`, the whole scope of its final in
plain words (short sentences, one idea per line, a small example before any formula), listed as the first card on the
Study tab. While a final is ahead, Today shows a **Finals review** panel (`Finals.tsx`): each final from the term calendar
in date order with its date and time, its review page and its prep page; the Coming up link for such a final opens the
review page, and its prep page links to it too. Update a review page when a late lecture is logged.
A course may add `04-ask-kraal.md` (PHIL 385 has one, 2026-09-14): the running list of questions to put to
the instructor plus an Answered table; add the file to `MAIN` and `MAIN_TAB` in `notes-app/src/files.ts` to give it a card on Study, Materials or Progress (Materials when `MAIN_TAB` leaves it out). Conventions the
site relies on (Matt, 2026-09-11): syllabus = grading, exam format, project, one schedule, then a `## To verify`
checklist that renders on the course's Materials tab (hidden in the syllabus view); logistics = short bullets + one dates
table; anything kept only for Claude (office hours, Canvas IDs, site maps) goes under `## Reference (for Claude)`,
which the viewer folds shut. No provenance lines ("pulled from…") in either. Today's **Coming up** panel parses the ledger's `## Term calendar` table by the Date cell
(`Fri Sep 25, 18:00`, and an exam's time as a span, `Fri Oct 30, 14:00–14:50`; a `→` range keeps its end; `~` =
approximate) — keep that cell format when adding rows.
Its fifth column, Kind, marks the countdown rows `term.py` reads: such a row needs one weekday date, and a UBC row
can only be `admin`. A past exam row keeps its Kind and time, because the lecture count skips a lecture an exam
replaced and clearing the row shifts every later lecture number. A Kind row that does not parse, an exam with only
a start time included, stops every script that reads the dates (term.py, things_plan.py, quiz_pick.py,
quiz_grade.py, fetch_status.py), so run term.py after editing the table.
The ledger page (`#/ledger.md`) renders as a dashboard: a **Due now** panel showing the `## Due now` block that `quiz_pick.py` writes on every run (the site never decides what is due), titled `Due now · N topics · <date>` (`nothing due` when nothing is), the date coming from the block's hidden first line `<!-- due as of YYYY-MM-DD -->` and gaining `(N days old)` when stale; the panel shows the sweep count, readiness lines and frozen line, or an error panel when the block is out of format; All topics' Next column and a course page's Revision panel show the block's standing (overdue, `Midterm sweep`, frozen per its frozen bullets, or the next date), and a Calibration panel per course sits under All topics once grades carry a confidence. Then All topics, the hard-dates table and the Session log, each paged 10 rows at a time; every markdown table over 10 rows pages the same way. A link can target a section as `#/<file>.md#<heading-slug>`, where the slug is a `## ` heading lowercased with each run of non-alphanumerics turned into `-` (a `### ` heading uses the parent section’s slug, `--`, and its own slug); a chat app that escapes the second # as `%23` still lands on the section. The sidebar has a Light / Auto / Dark switch stored in `localStorage` under the key `theme`; Auto follows the OS setting. A gear left of the search opens Settings: the same theme switch plus "Secret visuals", a Minecraft-style easter egg: an Off · Abstract · Blobs · Wireframe switch (Matt, 2026-10-09: one click each, no cycling) that puts abstract bars, blur or a wireframe look over the content (key `visual`; the popover stays readable and every link keeps working), a Colours row with five palettes of the same soft look (Mist is the default, then Sage, Lavender, Sand and Slate; key `palette`, applied as `data-palette` on the root), and a Version row showing the build time (no Check now button, Matt 2026-10-02). **The site keeps itself current** (Matt, 2026-09-21): the build writes `version.json` next to the bundle, and an open tab compares it with its own build stamp at load, every five minutes and whenever the tab comes back into view. A newer build reloads a hidden or just-opened tab on the spot and puts the page back at the same scroll position; a tab he is looking at gets a bottom-right toast with Reload now and Hide and reloads the next time he opens another page (a jump within the same page does not count). A tab reloads for a given build at most once every few minutes, so a lagging cache cannot loop. Each history entry keeps its scroll position, so Back, Forward and a reload land where he was, and React, the markdown pipeline, KaTeX and highlight.js build into their own chunks, so a deploy that changes only the app or notes leaves them cached on his phone. **Wide screens get a Notion-style section rail** (Matt, 2026-10-02): thin bars at the right edge of any page with three or more sections, no box around it, with the section names shown faintly beside the bars when there is room and brighter on hover; a click jumps to the section. Under 1000px the old chip row shows instead. On the ledger page, Grades so far renders as course chips plus one small chip per scored item (the Score cell stays free text in the file; `parseLedgerGrades` in `markdown.ts`, which the what-if panel shares, reads `Name N/M` fragments and drops "total hidden"), the Session log renders as day-grouped bullets with the first sentence as the title and the rest as sub-bullets behind a "more" link, the `### Recurring series` table under the term calendar is Series | Course | When | Note with a weekday rule (`Fridays, 23:59`) and one short note, never a list of dates, and ISO dates render as `Sep 29`. Question banks filter by section (the `## ` group titles) from the dropdown and by topic, lecture or type from the chips on a card, a card's topic being the ledger row its tag names (`matchTopic` in `stats.ts` mirrors quizlib's `match_topic`); topic names on Today, a course's Progress tab and the ledger link to the bank filtered to that topic (body-coloured until hovered). Once its answer is shown, a question card links to the relevant section of its lecture or reading when the question matches a passage clearly, or to the page otherwise (`notes-app/src/sources.ts`). Review offers a fresh related card after a saved miss when one is available, and `quiz_grade.py` ends by listing the pages behind the `X` and `~` grades. `links.md` renders as link groups per course (`LinksView`); its table keeps the planner's fourth column, which the site never shows. Question banks render as cards with
answers hidden until
clicked; `## Your notes` / `## Raw` sections fold into a collapsible; search is in the top bar
(`/` focuses it): a query matches any `##` section holding all its words, each hit links to that section (a syllabus checklist hit,
such as To verify, links to the course's Materials tab), and
results come 20 at a time with Show more; the sidebar is off-canvas — hover the left edge or pin with ☰.
The workspace is a **public** git repo, GitHub `matthlh/school-3-1` (2026-09-11). Every push to
`main` redeploys the app to https://matthlh.github.io/school-3-1/ via `.github/workflows/pages.yml`, after
`npm run parity` confirms that quizlib and the site read every question bank alike, topic, lec and type included (a
difference fails the deploy).
`routines/` is git-ignored on purpose — the briefs carry Gmail-derived personal detail — and Zoom
passcode links stay out of the repo (point at the Canvas Zoom tab instead). Two files there are tracked:
`routines/quiz-state.json`, because the site shows each question's history (dates, grades, confidence and cause), and
`routines/review-plan.json`, the Review page's queue (question ids, ledger row keys and exam dates only).
New history entries also carry review and session identities for reliable retry and undo.
His wrong answers and his reasons stay in the git-ignored `routines/quiz-private.json` (2026-11-06).
`private/` is git-ignored as well and exists only on his Mac: `course-intel.md` (grade data and what past students
say about each instructor) and `habits.json` (personal daily habits `things_plan.py` adds to HABITS; the plan runs
without them where the file is missing). The repo is linked from his resume, so anything about his health or another
person goes there, never in a tracked file. A student's email address (a TA's included) stays out of tracked files;
instructors' and staff @ubc.ca addresses may stay.
`publish.sh` (repo root) runs only on main (on any other branch or a detached HEAD it stops before
committing, since its push sends main) and there commits whatever changed, fetches GitHub's main and rebases onto it if another
session or a web edit moved it, then pushes; on a real conflict it aborts, keeps the local commit and names
the files (fix by hand, rerun). The morning check, quiz-me and lecture logging run it as their last step, so
the site updates itself. Outside those, commit/push only when asked. **Never add a `Co-Authored-By` /
AI-attribution trailer** to commits or PRs.
The preview runner can't read ~/Documents (macOS privacy block), so start it from Bash in the
background — `cd notes-app && npm run dev` — then `preview_start name=notes` attaches
(launch.json is URL-only). If port 8765 already answers, just attach. `npm run typecheck` before
committing changes to the app.

## Routing — which source answers what
He should never have to remember to tell me where to look. If a question falls in a row below, go
to that source first, silently, then answer. Never answer a deadline or grade question from memory.
| He asks about | Go to |
|---|---|
| a deadline, due date, grade, "is X posted", "did the prof say", announcements, bonus | Canvas / Piazza / PrairieLearn via `/morning-check` — if today's `routines/runs/` brief exists and it's the same day, read that first, else run the check and say so in one line |
| what's due for review, how he's doing, weakest topics | `ledger.md` + `quiz_pick.py --report` |
| office hours, links, tools, policies, section/lab details | `courses/<CODE>/03-logistics.md` |
| what a lecture covered, what a question's answer is | `courses/<CODE>/lectures/`, `02-questions.md` |
| what to ask the prof, what he already answered | `courses/<CODE>/04-ask-kraal.md` (PHIL 385) |
| what to do today / this week | Things3 via `things_plan.py`, `PREP.md` |
| why the system is shaped this way | `STUDY-SYSTEM.md`, `private/course-intel.md` (local only) |
| what past students say, prof reputation, exam style intel | `private/course-intel.md` (local only; refresh: RateMyProfessors, ratemycourses.io, old.reddit.com r/UBC through the Chrome tab — the fetch tools cannot reach Reddit) |
| what a posted deck or reading says, "pull the slides" | `courses/<CODE>/lectures/_NN-*.md` if staged, else the `canvadoc_text.js` recipe |
This file and `~/.claude/projects/…/memory/MEMORY.md` load automatically in every session started
in this folder; the skills listed above are always available. A session started in another folder
has none of this — tell him to open this folder.
**Codex shares all of it (2026-11-06).** `AGENTS.md` is a short entry point that tells Codex to read this file, and
`.agents/skills/` holds links to `.claude/skills/`, so both assistants run one copy of every rule and script. Edit
only the files here and under `.claude/skills/`; never copy them into `.agents/`.

## Things not to do
- Don't suggest rereading, highlighting, or recopying notes. Low-utility; costs time.
- Don't write summaries of his notes. Summarizing is his job and it's low-utility anyway.
- Don't pad. Short answers. He is optimizing for time.
