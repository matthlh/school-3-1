#!/usr/bin/env python3
"""Daily plan for Things3: fit today's to-dos into a fixed hour budget, roll the rest to tomorrow.

Usage:
  things_plan.py [--budget H] [--dry-run [--date YYYY-MM-DD]] [--no-lectures] [--no-ladder]
                 [--no-links] [--seed] [--week [--next-week]]
  things_plan.py --actual "TITLE=45m" [--actual …] [--dry-run]

`--date` plans as if it were that day and needs `--dry-run`, because Things3 schedules relative to the
real today. `--no-links` skips appending links.md URLs to the notes of matching to-dos.

`--actual "TITLE=45m"` records how long a completed to-do really took (found by its exact title, as
things_done.py finds one) in plan-state.json under "actuals", with its estimate tag and completion date,
and plans nothing. Every pair is checked before any is recorded, so one bad pair records nothing. Once a
tag has MIN_SAMPLES of them, the plan counts that tag as tag × the median of actual ÷ tag, and the Plan
today block names the factors in use.

`--week` is the weekly mode (Sundays, "plan my week"): it places next week's deadline-bound work and
undated P1 items on days — a hand-set day is kept if it fits, otherwise the project's rhythm day, else
the lightest day — and prints the brief's **Week ahead** block. On any other day it covers tomorrow
through Sunday; add `--next-week` for the coming Mon→Sun. Weekly owns when-dates; the daily run
owns Today/Tomorrow and never moves a future date. Tag `pin` = never move.

`--budget H` trims (or extends) that date and is remembered in plan-state.json, so a later run the
same day keeps the trim. Without one, the day before an
exam gets LIGHT_EVE of its budget.

The model (Matt, 2026-09-11): every to-do carries an estimate tag (15m / 30m / 1h / 2h / 3h;
`event` = a fixed slot, 0 h) and a priority tag (P1 must / P2 should / P3 whenever). Each morning
the planner fills a fixed budget (6 h/day, outside class) with the highest-priority work and moves
everything else out of Today so the Today list IS the day's plan. Whatever he doesn't finish is
still open tomorrow, gets a rollover bump, and competes again.

Steps:
  1. Dump every open to-do in Inbox, Someday, Upcoming and Anytime (Today's items come through
     Anytime). Inbox and Someday items are never planned, but they still count as existing, so an
     automatic to-do sitting there is not created again.
  2. Ensure the automatic to-dos exist: one "Log <CODE> lec N (<date>)" per unlogged lecture
     (term.py) with the LECTURE DATE as its deadline, so a missed close-out shows as overdue by
     the real date, not "due today"; for an async course (ASIA 250) it is "Watch + quiz <CODE> lec N
     · locks <date>" (2h) due at the mini-quiz hard lock — nothing is missed until then. Plus one
     per current PREP ladder step, recovering the latest applicable step after a missed run, named for its item ("T-3 STAT 251 Midterm · FULL TIMED
     MOCK"); once the item's date has passed (for an exam, from its day), its open steps are cancelled. Existing lecture to-dos
     are reconciled (title, deadline; tags only if untagged) and auto-completed once the lecture
     file exists, except an async one, which he ticks himself after the quiz. Today's two revision
     habits plus any in private/habits.json (HABITS; an open one from an earlier day or under an old title
     is cancelled) and the PHIL 385 Read/Log pair of every reading in its window (PHIL_READINGS; the reading's
     file completes both). Open-ended weekly
     to-dos (WEEKLY: novel pages, Friday revision block, questions for Kraal, groceries) are created
     one week ahead; `--seed` pre-creates the term's ASIA 250 watch+quiz to-dos.
  3. Candidates: when ≤ today, OR undated in Anytime, OR deadline ≤ today+PULL_IN_DAYS (a future
     when-date he set by hand is respected otherwise).
  4. Keep fixed events, then fill school and Personal work due within URGENT_DAYS → Career → other School →
     other Personal → other (Matt, 2026-11-19, replacing the 2026-11-06 School-first order; Personal joined the
     urgent group on 2026-12-01, after Groceries lost every day to Career and School).
     Within each group use deadline urgency → P-tag → was-planned → rollovers. Habits compete in
     their group; a missed habit is cancelled next time rather than rolled. No Career hours are reserved.
     P3 items are capped at P3_CAP_H so the day isn't padded with fluff.
  5. Clock: in printed order each line starts at DAY_START (planning the real today after that: now,
     rounded up to the quarter hour) or where the line before it ended, after any lecture, lab or exam
     it would overlap. The log of a lecture held later today waits until that lecture ends, and the
     lines after it go first meanwhile, so the plan still reads in the order to do it. A line that
     would end after STUDY_END leaves today's plan: one already in Today rolls to tomorrow like any
     other item that did not fit, and one that was not (undated, or pulled in from a later date by its
     deadline) stays where it is.
  6. Apply: selected → scheduled Today. Was-in-Today-but-lost → scheduled Tomorrow (+1 rollover in
     routines/plan-state.json). Unpicked Anytime items stay put.
     Stuck (stuck()): a to-do that loses again after STUCK_AFTER rollovers stops competing blindly. One that is
     pinned, P1, or due within STUCK_KEEP_DAYS (overdue included) still rolls to tomorrow and is flagged for a
     decision. Any other one moves out of the daily plan with a note saying why and when: a P3 with no deadline
     goes to Someday; any other goes to the day the weekly planner would pick (free_day), a day of next week when
     it has no deadline, else a day from the day after tomorrow to the end of next week, before its deadline when
     one has room. One that comes back and gets stuck again goes to Someday when it has no deadline, else it is
     flagged; one he brought back from Someday is only flagged. A move does not count as a rollover, and nothing
     changes a deadline. state["stuck"] keeps the last move per to-do id.
  7. Print the brief block: Plan today (a start time on each P1) / Rolled to tomorrow / Stuck (the flagged
     to-dos, most rolled first, and a count of the moved ones) / Needs an estimate / warnings / a Cushion
     line per date within CUSHION_DAYS that has an exam, deliverable, paper or assignment, counting all the
     work due before it / First thing tomorrow. The Time check
     comes last: its query runs after the plan is applied, so a failure there leaves the plan in place.
"""
import argparse, datetime as dt, json, os, re, statistics, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("SCHOOL_ROOT") or os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))   # the workspace this script sits in
STATE = os.path.join(ROOT, "routines", "plan-state.json")
LINKS_MD = os.path.join(ROOT, "links.md")   # course tool links; rows with a match column get attached to to-do notes
sys.path.insert(0, HERE)
import term, things_add

# ---- knobs (edit here) -------------------------------------------------------------------------
BUDGET_H = {0: 6, 1: 6, 2: 6, 3: 6, 4: 6, 5: 6, 6: 6}   # Mon..Sun, hours of work outside class
LIGHT_EVE = 0.5          # the day before an exam plans this share of its budget (a --budget for that date still wins)
PULL_IN_DAYS = 1         # a when-date later than today is respected unless the deadline is within N days
P3_CAP_H = 1.5           # at most this much P3 work per day
DAY_START = "09:00"      # suggested start times run from here (a later run for today: from now), around lectures, labs and exams
STUDY_END = "22:30"      # sleep: nothing in the plan ends later; a line that would leaves today's plan (docstring step 5)
CUSHION_DAYS = 14        # a Cushion line for each date within N days that has an exam, deliverable, paper or assignment
MIN_SAMPLES = 5          # a tag plans as tag × median(actual ÷ tag) once --actual has timed this many of it
STUCK_AFTER = 5          # a to-do that has rolled this many times and loses again is stuck: moved out or flagged (step 6)
STUCK_KEEP_DAYS = 3      # a stuck to-do due within N days, or overdue, stays in the daily plan and is flagged, never moved
STUCK_SHOW = 5           # the Stuck block names this many flagged to-dos, most rolled first, and counts the rest
DEFAULT_EST_H = 0.5      # untagged items count as this and get flagged
EST = {"15m": 0.25, "30m": 0.5, "1h": 1.0, "2h": 2.0, "3h": 3.0, "event": 0.0}
PRIO_SCORE = {"P1": 300, "P2": 150, "P3": 0}
MON, TUE, WED, THU, FRI, SAT, SUN = range(7)
WEEKLY_AHEAD = 7         # a weekly to-do is created this many days before its date (Upcoming shows next week's)
WEEKLY = [               # open-ended weekly to-dos; tick one and it stays ticked (never re-created)
    dict(day=MON, title="Golden Pavilion: read 30–35 pages (week of {d:%b %-d})", project="ASIA 250", tags="2h, P2", due_days=6,
         first=dt.date(2026, 9, 14), last=dt.date(2026, 11, 16),
         notes="Mishima, The Temple of the Golden Pavilion (~260 pp; epub on Canvas, files/47240876). ~30–35 pp/week keeps the Dec 10 paper on schedule. Note page reached + one thing worth quoting."),
    dict(day=FRI, title="Revision block — quiz me ({d:%b %-d})", area="UBC", tags="2h, P1", due_days=0,
         first=dt.date(2026, 9, 18), last=dt.date(2026, 12, 4),
         notes="Fri 3–5 pm, not optional, not moveable (PREP.md). Start with 'friday set': four STAT 251 long problems on paper against a clock, about 30 minutes. Then say 'quiz me' for the overdue ledger topics."),
    dict(day=MON, title="Questions for Kraal (week of {d:%b %-d})", project="PHIL 385", tags="15m, P2", due_days=1,
         first=dt.date(2026, 9, 14), last=dt.date(2026, 11, 30),
         notes="The running list is courses/PHIL385/04-ask-kraal.md (Ask Kraal tab on the notes site). Office hours Wed 12:15-12:45 on Zoom, link on the Canvas front page; email anders.kraal@ubc.ca a day ahead for a slot. Say 'questions for Kraal' here to top the page up from the week's lectures and readings, and paste his answers back so the notes get corrected."),
    dict(day=SAT, title="Groceries ({d:%b %-d})", area="Personal", tags="1h, P2", due_days=1,
         first=dt.date(2026, 9, 19), last=dt.date(2026, 12, 19), notes="Before Sunday meal prep."),
]
PROJECT_OF = {"STAT251": "STAT 251", "PHIL385": "PHIL 385", "CPSC310": "CPSC 310", "ASIA250": "ASIA 250"}
# Daily revision habits (Matt, 2026-09-11): created for today with the date in the title; an open
# one from an earlier day is cancelled — a missed habit is not a debt that rolls over. Each counts
# against the budget but gets no start time: its slot is in its title (the bus, bed).
# (title, tags, notes, area)
HABITS = [("Deck: answer the 6 on the bus, tick key points", "15m, P1",
           "Open the Transit Deck page linked in this morning's brief. Answer each question in your head, then open its "
           "answer and tick each key point your answer had. Once all 6 are done, say `grade my deck` in Claude and the "
           "ledger updates itself.", "UBC"),
          ("Quiz me: 10 min before bed", "15m, P1",
           "Say `quiz me` in Claude (School 3-1 folder). Ten questions, interleaved, whatever is due. Not a reread.", "UBC")]
PRIVATE_HABITS = os.path.join(ROOT, "private", "habits.json")

def private_habits(path=PRIVATE_HABITS):
    """Personal daily habits kept out of the public repo (private/ is gitignored): a JSON list of {title, tags, notes,
    area} that joins HABITS and behaves exactly like it. No file means no extra habits; one that does not parse is
    named on stderr and skipped, so a typo in it never stops the plan."""
    try:
        with open(path, encoding="utf-8") as f:
            return [(h["title"], h["tags"], h.get("notes", ""), h.get("area", "Personal")) for h in json.load(f)]
    except FileNotFoundError:
        return []
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"things_plan: skipping {path}: {e}", file=sys.stderr)
        return []

HABITS += private_habits()
# Paused habits (Matt, 2026-11-04: "Remove the daily quizing for now, I haven't been doing it"). They stay in HABITS so
# HABIT_RE still knows them, but none is created, and an open one is cancelled like a missed habit. Take a title out
# of this set to restart it.
PAUSED_HABITS = {"Deck: answer the 6 on the bus, tick key points", "Quiz me: 10 min before bed"}
# Titles a habit had before, old → new. An open habit under an old title is cancelled like a missed one, and one he
# ticked today counts as today's new one ticked. Drop an entry once no open to-do carries its title.
RENAMED_HABITS = {"Deck: answer the 6 on the bus, reply grades": "Deck: answer the 6 on the bus, tick key points",
                  "Deck: answer the 6 on the bus, tap grades": "Deck: answer the 6 on the bus, tick key points"}
HABIT_RE = re.compile("^(?:" + "|".join(re.escape(h) for h in [title for title, _, _, _ in HABITS] + list(RENAMED_HABITS))
                      + r") \([A-Z][a-z]{2} \d{1,2}\)$")   # a habit's exact title plus its date, like (Oct 6)
# PHIL 385 readings from the syllabus schedule: (slug, title, first class, last class). Two to-dos
# each, created from READ_AHEAD_DAYS before the first class: `Read PHIL385: …` (due the first class,
# created until the last; skipped if any open to-do already mentions the title — he makes his own) and
# `Log PHIL385 reading: …` (due the last class, chased LOG_WINDOW_DAYS past it).
# courses/PHIL385/readings/<slug>.md completes both; when the window closes, an open one is cancelled.
_d = lambda m, d: dt.date(2026, m, d)
PHIL_READINGS = [
    ("preface", "Preface", _d(9, 11), _d(9, 11)),
    ("unhappiest-one", "The Unhappiest One", _d(9, 14), _d(9, 18)),
    ("crop-rotation", "Crop Rotation", _d(9, 21), _d(9, 23)),
    ("ancient-tragedy", "Ancient Tragedy's Reflection in the Modern", _d(9, 25), _d(9, 28)),
    ("musical-erotic", "The Musical Erotic", _d(10, 5), _d(10, 14)),
    ("seducers-diary", "Seducer's Diary", _d(10, 19), _d(10, 23)),
    ("diapsalmata", "Diapsalmata", _d(10, 19), _d(10, 28)),
    ("aesthetic-validity", "Aesthetic Validity of Marriage", _d(11, 2), _d(11, 6)),
    ("equilibrium", "Equilibrium", _d(11, 13), _d(11, 18)),
    ("sermon-later", "The Sermon and later writings", _d(11, 23), _d(11, 27)),
    ("jaspers-marcel", "Jaspers and Marcel", _d(11, 30), _d(11, 30)),
    ("heidegger", "Heidegger", _d(12, 2), _d(12, 2)),
    ("sartre-beauvoir", "Sartre and de Beauvoir", _d(12, 4), _d(12, 4)),
    ("camus", "Camus", _d(12, 7), _d(12, 7)),
]
READ_AHEAD_DAYS, LOG_WINDOW_DAYS = 7, 21     # create a reading's to-dos a week before its first class; keep chasing a log 3 weeks after its last
ASYNC_LOCK_DAYS = {"ASIA250": 7}   # async course → days from lecture publish to its mini-quiz hard lock
ASYNC_LOCK_OVERRIDE = {("ASIA250", 5): dt.date(2026, 10, 13),   # lock moved by the instructor (lec 5: Thanksgiving, announced Oct 5)
                       ("ASIA250", 8): dt.date(2026, 11, 12)}   # lec 8: reading break, Mini-Quiz 8 due Nov 12 (announced Nov 2)
# weekly mode (--week): preferred days per project/area from PREP.md's weekly rhythm
RHYTHM = {"STAT 251": [MON, WED, FRI], "CPSC 310": [TUE, WED], "PHIL 385": [THU, MON], "ASIA 250": [WED, TUE],
          "Career": [TUE, THU], "Personal": [SAT, SUN]}
WEEKEND_PENALTY_H = 3.0  # a weekend day looks this much fuller when choosing a day, so weekdays fill first
WEEK_HORIZON = 3         # also place items due within N days after the week ends
# -----------------------------------------------------------------------------------------------

LEC_RE = r"^(?:Log|Watch \+ (?:log|quiz)) {code} lec (\d+)\b"

def lecture_todo(code, n, d):
    """Canonical (title, tags, when, deadline, notes) for lecture n of `code`, held/published on d."""
    if code in ASYNC_LOCK_DAYS:
        lock = ASYNC_LOCK_OVERRIDE.get((code, n), d + dt.timedelta(days=ASYNC_LOCK_DAYS[code]))
        return (f"Watch + quiz {code} lec {n} · locks {lock:%b %-d}", "2h, P1", d, lock,
                f"Nothing is missed until the mini-quiz locks {lock:%a %b %-d} 23:59.\n"
                f"- Watch the lecture.\n"
                f"- One page of notes, then `log {code} lec {n}` here.\n"
                f"- The week's readings: courses/{code}/03-logistics.md\n"
                f"- Open-book quiz — covers the lecture AND the readings.\n"
                f"- Tick this yourself after the quiz.")
    return (f"Log {code} lec {n} ({d:%b %-d})", "15m, P1", d, d,
            f"Send a photo of your page (or a rough dump) to Claude in the School 3-1 folder and say `log {code} lec {n}`.\n"
            f"Claude files the notes, writes the questions and adds the topics to the ledger. This to-do closes itself on the next morning check.")

ISO = r'''
on iso(d)
	if d is missing value then return ""
	set y to year of d as integer
	set m to month of d as integer
	set dd to day of d as integer
	return (y as string) & "-" & text -2 thru -1 of ("0" & m) & "-" & text -2 thru -1 of ("0" & dd)
end iso
'''
DUMP = ISO + r'''
on row(t, ln)
	tell application "Things3"
		set pn to ""
		try
			set pn to name of project of t
		end try
		set an to ""
		try
			set an to name of area of t
		end try
		set tg to ""
		try
			set tg to tag names of t
		end try
		set wd to missing value
		try
			set wd to activation date of t
		end try
		set dd to missing value
		try
			set dd to due date of t
		end try
		return ln & tab & id of t & tab & name of t & tab & pn & tab & an & tab & my iso(wd) & tab & my iso(dd) & tab & tg & linefeed
	end tell
end row
tell application "Things3"
	set out to ""
	repeat with p in projects
		if status of p is open then
			set an to ""
			try
				set an to name of area of p
			end try
			set out to out & "PROJECT" & tab & name of p & tab & an & linefeed
		end if
	end repeat
	repeat with ln in {"Inbox", "Someday", "Upcoming", "Anytime"}
		repeat with t in to dos of list ln
			set out to out & my row(t, ln as string)
		end repeat
	end repeat
	return out
end tell
'''

class Todo:
    def __init__(self, id, name, project, area, when, due, tags, lst):
        self.id, self.name, self.project, self.area, self.lst = id, name, project, area, lst
        self.when = dt.date.fromisoformat(when) if when else None
        self.due = dt.date.fromisoformat(due) if due else None
        self.set_tags(tags)
        self.score = 0
    def set_tags(self, tags):
        self.tags = [x.strip() for x in tags.split(",") if x.strip()]
        self.est_tag = next((t for t in self.tags if t in EST), None)
        self.est = EST[self.est_tag] if self.est_tag else DEFAULT_EST_H
        self.is_event = "event" in self.tags
        prios = [t for t in self.tags if t in PRIO_SCORE]
        self.prio = prios[0] if prios else None
    @property
    def is_habit(self):
        return bool(HABIT_RE.match(self.name))
    def where(self):
        return self.project or self.area or "—"

def osa(script):
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip())
    return r.stdout

def dump():
    proj_area, todos, seen = {}, [], set()
    for line in osa(DUMP).split("\n"):
        if not line.strip():
            continue
        f = line.split("\t")
        if f[0] == "PROJECT":
            proj_area[f[1]] = f[2]
            continue
        lst, id_, name, project, area, when, due, tags = (f + [""] * 8)[:8]
        if id_ in seen:               # Today items also appear in Anytime; first list wins
            continue
        seen.add(id_)
        todos.append(Todo(id_, name, project, area or proj_area.get(project, ""), when, due, tags, lst))
    return todos

def completed(title=None, day=None):
    """[(Todo, completion date)] of the completed to-dos titled exactly `title` (found the way things_done.py finds an
    open one), or, without a title, of those completed on `day`. The time check and --actual both use it."""
    k = (day - dt.datetime.now().astimezone().date()).days if title is None else 0
    match = f"name is {_as_text(title)}" if title is not None else "completion date ≥ d0 and completion date < d1"
    out = osa(ISO + f'''tell application "Things3"
	set theBase to current date
	set time of theBase to 0
	set d0 to theBase + ({k}) * days
	set d1 to d0 + 1 * days
	set out to ""
	repeat with t in (to dos whose status is completed and {match})
		set tg to ""
		try
			set tg to tag names of t
		end try
		set out to out & name of t & tab & tg & tab & my iso(completion date of t) & linefeed
	end repeat
	return out
end tell''')
    rows = [line.split("\t") for line in out.split("\n") if line.strip()]
    return [(Todo("", name, "", "", "", "", tags, "Logbook"), dt.date.fromisoformat(done)) for name, tags, done in rows]

def load_links():
    """links.md rows that have a to-do match column → [(course, name, url, compiled regex)]."""
    rules = []
    try:
        for line in open(LINKS_MD, encoding="utf-8"):
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4 or cells[0] in ("Course", "") or set(cells[0]) <= {"-"} or not cells[3]:
                continue
            course, name, url, match = cells[:4]
            alts = [a.strip() for a in match.split(";") if a.strip()]
            rules.append((course, name, url, re.compile("|".join(alts), re.I)))
    except FileNotFoundError:
        pass
    return rules

def _as_text(s):
    """Python str → AppleScript string expression (newlines via linefeed)."""
    parts = [p.replace("\\", "\\\\").replace('"', '\\"') for p in s.split("\n")]
    return " & linefeed & ".join(f'"{p}"' for p in parts)

def attach_links(todos, dry):
    """Append matching links.md URLs to the notes of open course to-dos that don't carry them yet.
    A course row only fires for to-dos in that course's project (or with the code in the title), so a
    broad pattern like 'project' can't leak onto Career items. Returns one log line per to-do touched."""
    rules = load_links()
    if not rules:
        return []
    lines = []
    for t in todos:
        if t.lst == "Someday":
            continue
        hits = []
        for course, name, url, rx in rules:
            pretty = re.sub(r"^([A-Z]+)(\d+)$", r"\1 \2", course)
            in_course = course == "ALL" or pretty in (t.project or "") or course in t.name.replace(" ", "")
            if in_course and rx.search(t.name) and (name, url) not in hits:
                hits.append((name, url))
        if not hits:
            continue
        # a dry run's new to-dos are placeholders (id "new-…") that Things3 has never seen, so they have no notes yet
        notes = "" if t.id.startswith("new-") else osa(f'tell application "Things3" to get notes of to do id "{t.id}"').rstrip("\n")
        new = [(n, u) for n, u in hits if u not in notes]
        if not new:
            continue
        add = "Links:\n" + "\n".join(f"- {n} — {u}" for n, u in new)
        body = _as_text((notes + "\n\n" if notes else "") + add)
        if not dry:
            osa(f'tell application "Things3" to set notes of to do id "{t.id}" to {body}')
        lines.append(f"{t.name[:48]} ← {', '.join(n for n, _ in new)}")
    return lines

def load_state():
    """plan-state.json, or a fresh state on the first run. A file that exists but does not parse stops the run: starting
    over would forget every auto to-do he closed by hand and re-create them."""
    if not os.path.exists(STATE):
        return {"rolled": {}, "last": {}}
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise SystemExit(f"{STATE} is not valid JSON ({e}). Fix or restore it before planning.")

def fmt_h(h):
    return f"{h:g} h" if h >= 1 or h == 0 else f"{int(h * 60)}m"

def est_factors(state):
    """{estimate tag: median of actual ÷ estimate} for every tag with MIN_SAMPLES or more recorded times."""
    ratios = {}
    for a in state.get("actuals", {}).values():
        ratios.setdefault(a["est"], []).append(a["min"] / 60 / EST[a["est"]])
    return {tag: statistics.median(r) for tag, r in ratios.items() if len(r) >= MIN_SAMPLES}

def planned_h(tag, factors):
    """Hours the plan counts for an estimate tag: the tag, or tag × its factor to the quarter hour (15m at least)."""
    return max(0.25, round(EST[tag] * factors[tag] * 4) / 4) if tag in factors else EST[tag]

def exams_on(d):
    """The term.key_dates() exams on date d."""
    return [k for k in term.key_dates() if k.kind == "exam" and k.date == d]

RANK_DAY = dt.date.today()   # main() sets it to the planned day
URGENT_DAYS = 2               # school or Personal work due from RANK_DAY to RANK_DAY + this still goes before Career

def is_school(t):
    """Project membership also identifies school items without an area."""
    return t.area in ("UBC", "School") or t.project in PROJECT_OF.values()

def area_rank(t):
    """Career first (Matt, 2026-11-19), except school and Personal work due within URGENT_DAYS (Personal: Matt,
    2026-12-01): urgent School and Personal, Career, other School, other Personal, other. Overdue work ranks with the
    rest of its area. A habit's deadline is only its day stamp, so a Personal habit is never urgent."""
    urgent = bool(t.due) and RANK_DAY <= t.due <= RANK_DAY + dt.timedelta(days=URGENT_DAYS)
    if is_school(t):
        return 0 if urgent else 2
    if t.area == "Personal":
        return 0 if urgent and not t.is_habit else 3
    return 1 if t.area == "Career" else 4

def task_order(t):
    """Area order, then daily urgency; shared by daily selection and printed plans."""
    return (area_rank(t), -t.score, t.due or dt.date.max, t.est, t.name)

def held_today(code, d):
    """Whether course `code` holds a lecture on d (term.lecture_dates, so not on a skip or exam day), and its number."""
    held = term.lecture_dates(code, d)
    return (bool(held) and held[-1] == d), len(held)

def class_slots(d):
    """[(start, end)] in minutes after midnight of every lecture, lab and exam on d: a course's lecture when it holds one
    that day, its labs on their weekdays within its term except NO_CLASS days, and every exam with a time."""
    slots = []
    for code, c in term.COURSES.items():
        if c["time"] and held_today(code, d)[0]:
            slots.append(term.span(*c["time"]))
        if c["start"] <= d <= c["end"] and d not in term.NO_CLASS:
            slots += [term.span(hhmm, minutes) for days, hhmm, minutes in c["labs"] if d.weekday() in days]
    slots += [(term.to_min(k.start), term.to_min(k.end)) for k in exams_on(d) if k.start]
    return sorted(slots)

class Auto:
    """The planner's own to-dos for one run: create, close and rename them, and log each change in `lines`.
    state["auto"] maps every title it ever created to its Things id, so a title whose id is no longer open was ticked
    or cancelled by hand and is never created again; `register` lists the titles to map after the run. A created
    to-do joins `todos` as a placeholder (id "new-…"), so a dry run plans it like a real run does."""
    def __init__(self, today, todos, dry, state):
        self.today, self.todos, self.dry, self.state = today, todos, dry, state
        self.known = state.setdefault("auto", {})
        self.open_ids = {t.id for t in todos}
        self.by_title = {t.name: t for t in todos}
        self.lines, self.register = [], []

    def closed_by_hand(self, title):
        return title in self.known and self.known[title] not in self.open_ids

    def create(self, title, tags, project=None, area=None, when=None, deadline=None, notes=None):
        """Add the to-do, unless one with this title is open or he closed it by hand."""
        if title in self.by_title or self.closed_by_hand(title):
            return
        iso = lambda d: d.isoformat() if d else ""
        if not self.dry:
            things_add.add_todo(title, project=project, area=area, when=iso(when) or None, deadline=iso(deadline) or None,
                                tags=tags, notes=notes)
        t = Todo("new-" + title, title, project or "", "UBC" if project else area, iso(when), iso(deadline), tags,
                 "Upcoming" if when and when > self.today else "Anytime")
        self.todos.append(t)
        self.by_title[title] = t
        self.lines.append(f"added: {title}")
        self.register.append(title)

    def close(self, t, status, why=None):
        """Set an open to-do's status to completed or canceled."""
        if not self.dry:
            osa(f'tell application "Things3" to set status of to do id "{t.id}" to {status}')
        self.lines.append(f"{'completed' if status == 'completed' else 'cancelled'}: {t.name}" + (f" ({why})" if why else ""))
        self.todos.remove(t)
        if self.by_title.get(t.name) is t:
            del self.by_title[t.name]

    def rename(self, t, title):
        """Retitle an open to-do, and move its state["auto"] entry to the new title."""
        if not self.dry:
            osa(f'tell application "Things3" to set name of to do id "{t.id}" to {_as_text(title)}')
        self.lines.append(f"renamed: {t.name} → {title}")
        if self.known.get(t.name) == t.id:
            del self.known[t.name]
        if self.by_title.get(t.name) is t:
            del self.by_title[t.name]
        t.name = title
        self.by_title[title] = t
        self.register.append(title)

def lecture_todos(auto, seed):
    """A close-out to-do per lecture held so far (lecture_todo); seed=True also creates every async (ASIA 250) lecture's
    for the whole term so Upcoming shows them. One whose log file exists is completed, except an async one, which he
    ticks himself after the quiz; one for a lecture term.py no longer has is cancelled; the rest are reconciled to the
    canonical title and deadline, and to its tags only when untagged."""
    today = auto.today
    for code, proj in PROJECT_OF.items():
        held = term.lecture_dates(code, today)
        total = term.lecture_dates(code, term.COURSES[code]["end"])    # whole term
        logged = term.logged_numbers(code)        # set of lecture numbers with a log file
        is_async = code in ASYNC_LOCK_DAYS         # async: the to-do is watch + quiz, he ticks it after the quiz
        existing = {}
        for t in list(auto.todos):
            m = re.match(LEC_RE.format(code=code), t.name)
            if not m:
                continue
            n = int(m.group(1))
            if not is_async and n in logged:       # lecture file exists → close the to-do
                auto.close(t, "completed")
            elif n > len(total):                   # lecture no longer in term.py (dropped/cancelled) → cancel
                auto.close(t, "canceled", f"no lecture {n} in term.py")
            else:
                existing[n] = t
        for i, d in enumerate(total):
            n = i + 1
            if not is_async and n in logged:
                continue
            title, tags, when, due, notes = lecture_todo(code, n, d)
            t = existing.get(n)
            if t is None:
                if i < len(held) or (seed and is_async):       # a future lecture only when seeding an async one
                    auto.create(title, tags, project=proj, when=when, deadline=due, notes=notes)
                continue
            auto.register.append(t.name)
            fixes = []                             # reconcile: real deadline + canonical title; tags only if untagged
            if t.due != due:
                k = (due - today).days
                fixes.append(f'set due date of to do id "{t.id}" to (theBase {"+" if k >= 0 else "-"} {abs(k)} * days)')
                t.due = due
            if t.name != title:
                fixes.append(f'set name of to do id "{t.id}" to "{title}"')
                t.name = title
            if not t.est_tag or not t.prio:
                fixes.append(f'set tag names of to do id "{t.id}" to "{tags}"')
                t.set_tags(tags)
            if fixes:
                if not auto.dry:
                    osa('tell application "Things3"\n  set theBase to current date\n  set time of theBase to 0\n  '
                        + "\n  ".join(fixes) + "\nend tell")
                auto.lines.append(f"fixed: {title} → due {due:%b %-d}")
                auto.register[-1] = title

def ladder_todos(auto):
    """The latest applicable PREP step for every key date still ahead, titled `T-<days left> <project> <name> · <step>`,
    P1, due today. A key date is ahead until the day after it, or for an exam until its day (PREP's exam day is
    "Nothing"); after that its open steps are cancelled and none is created. Missed prerequisites are listed in the
    current task's notes rather than creating every old daily block. A manually closed step stays closed.
    Switch-over from the titles without the name (`T-<days left> <project> · <step>`), which the old code shared across
    a course's items: an open one stood in for every later item's same step, so it goes to the soonest item ahead whose
    step has fired. It is renamed to that item's title, or cancelled when that item already has the step, open or
    ticked, or when no such item is left. One closed under the old title stays closed, and if it was in today's earlier
    plan (state["last"]), today's renamed step counts as closed too."""
    today, last = auto.today, auto.state.get("last", {})
    planned = set(last.get("selected", []) + last.get("rolled", [])) if last.get("date") == today.isoformat() else set()
    ahead = lambda k: k.date > today if k.kind == "exam" else k.date >= today
    steps = []                                        # (key date, days left, fired, estimate, title, old title)
    for k in term.key_dates():
        for left, (text, est) in term.LADDERS.get(k.kind, {}).items():   # an admin date has no ladder
            if left:
                proj, step = PROJECT_OF[k.course], re.sub(r"^T-\d+ ", "", text)
                steps.append((k, left, k.date - dt.timedelta(days=left), est,
                              f"T-{left} {proj} {k.name} · {step}", f"T-{left} {proj} · {text}"))
    for old in dict.fromkeys(s[5] for s in steps):
        t = auto.by_title.get(old)
        if t is None:
            continue
        owners = [s for s in steps if s[5] == old and s[2] <= today and ahead(s[0])]
        if not owners:
            auto.close(t, "canceled", "the item it was for is past")
            continue
        k, _, _, _, title, _ = min(owners, key=lambda s: s[0].date)
        if title in auto.by_title or auto.closed_by_hand(title):
            auto.close(t, "canceled", f"{k.name} already has this step")
        else:
            auto.rename(t, title)
    current = {}
    for step in steps:
        k, _, fired, _, _, _ = step
        if ahead(k) and fired <= today and (k not in current or fired > current[k][2]):
            current[k] = step
    for k, left, fired, est, title, old in steps:
        if fired == today and old in planned and auto.closed_by_hand(old):
            auto.known[title] = auto.known[old]
        if not ahead(k):
            if title in auto.by_title:
                auto.close(auto.by_title[title], "canceled",
                           f"{k.name} is today" if k.date == today else f"{k.name} on {k.date:%b %-d} is past")
        elif current.get(k) == (k, left, fired, est, title, old):
            missed = [s for s in steps if s[0] == k and s[2] < fired
                      and s[4] not in auto.by_title and s[4] not in auto.known]
            notes = f"Ladder step for {k.label} on {k.date:%a %b %-d}. From PREP.md."
            if fired < today or missed:
                notes += "\nRecovery after a missed planner run: use this current step, not a pile of old daily blocks."
            if missed:
                notes += "\nEarlier steps with no completion record: " + "; ".join(s[4] for s in sorted(missed, key=lambda s: s[2])) + "."
                notes += " Check the missing prerequisites inside this block before continuing."
            auto.create(title, f"{est}, P1", project=PROJECT_OF[k.course], when=today, deadline=today,
                        notes=notes)

def habit_todos(auto):
    """Today's habits (HABITS minus PAUSED_HABITS), each in its own area, due today. Any other open habit is cancelled: one
    from an earlier day, since a missed habit is not a debt that rolls over, one under an old title (RENAMED_HABITS), and a
    paused one."""
    today = auto.today
    on = lambda title: f"{title} ({today:%b %-d})"
    for old, new in RENAMED_HABITS.items():                 # ticked today under its old title: today's is done
        if auto.closed_by_hand(on(old)):
            auto.known[on(new)] = auto.known[on(old)]
    live = [h for h in HABITS if h[0] not in PAUSED_HABITS]
    current = [on(title) for title, _, _, _ in live]
    paused = {on(title) for title in PAUSED_HABITS}
    for t in [t for t in auto.todos if t.is_habit and t.name not in current]:
        auto.close(t, "canceled", "the habit is paused" if t.name in paused
                   else "its title changed" if t.name.endswith(f"({today:%b %-d})") else "a missed habit does not roll over")
    for title, tags, notes, area in live:
        auto.create(on(title), tags, area=area, when=today, deadline=today, notes=notes)

def reading_todos(auto):
    """The PHIL 385 Read/Log pair of every reading whose window is open. The reading's file completes both; when the
    window closes, an open one is cancelled. The Read is skipped when any open to-do already names the reading (he
    made his own) and is not created after its last class."""
    today = auto.today
    for slug, name, first, last in PHIL_READINGS:
        read, log = f"Read PHIL385: {name} (class {first:%b %-d})", f"Log PHIL385 reading: {name}"
        logged = os.path.exists(os.path.join(ROOT, "courses", "PHIL385", "readings", f"{slug}.md"))
        live = first - dt.timedelta(days=READ_AHEAD_DAYS) <= today <= last + dt.timedelta(days=LOG_WINDOW_DAYS)
        for t in [t for t in auto.todos if t.name in (read, log)]:
            if logged:
                auto.close(t, "completed")
            elif not live:
                auto.close(t, "canceled", f"{LOG_WINDOW_DAYS} days past its last class")
        if logged or not live:
            continue
        auto.create(log, "15m, P1", project="PHIL 385", deadline=last,
                    notes=f"Send Claude the 3 to 6 questions you wrote while reading, plus anything unclear (not photos "
                          f"of pages), and say `log PHIL385 reading {name}`. Claude saves courses/PHIL385/readings/{slug}.md, "
                          f"and this to-do closes itself on the next morning check.")
        his = any(name.lower() in t.name.lower() for t in auto.todos if t.name not in (read, log))
        span = f"on {first:%a %b %-d}" if last == first else f"from {first:%a %b %-d} to {last:%a %b %-d}"
        if today <= last and not his:
            auto.create(read, "1h, P1", project="PHIL 385", deadline=first,
                        notes=f"Discussed in class {span}. Write 3 to 6 questions while you read, "
                              f"plus anything unclear; the Log to-do sends them to Claude.")

def weekly_todos(auto):
    """The open-ended WEEKLY to-dos (novel pages, Friday revision block, questions for Kraal, groceries), each created
    WEEKLY_AHEAD days before its date."""
    today = auto.today
    for w in WEEKLY:
        d = today + dt.timedelta(days=(w["day"] - today.weekday()) % 7)
        while d <= today + dt.timedelta(days=WEEKLY_AHEAD):
            if w["first"] <= d <= w["last"]:
                auto.create(w["title"].format(d=d), w["tags"], project=w.get("project"), area=w.get("area"), when=d,
                            deadline=d + dt.timedelta(days=w["due_days"]), notes=w["notes"])
            d += dt.timedelta(days=7)

def ensure_auto_todos(today, todos, dry, state, seed=False):
    """Make the planner's own to-dos real: lecture close-outs, ladder steps, the daily habits, the PHIL 385 reading pairs
    and the WEEKLY to-dos. Returns (log lines, titles to register)."""
    auto = Auto(today, todos, dry, state)
    lecture_todos(auto, seed)
    ladder_todos(auto)
    habit_todos(auto)
    reading_todos(auto)
    weekly_todos(auto)
    return auto.lines, auto.register

def plan(today, budget, todos, state):
    rolled = state.get("rolled", {})
    cands = []
    for t in todos:
        if t.lst in ("Inbox", "Someday"):
            continue
        if (t.when and t.when <= today) or (t.when is None) or (t.due and (t.due - today).days <= PULL_IN_DAYS):
            cands.append(t)                    # a hand-set future when-date holds unless the deadline is imminent
    for t in cands:
        s = 0
        if t.due:
            d = (t.due - today).days
            # Due today or tomorrow is still winnable, so it outranks work whose date has already passed by more than
            # the was-planned and rollover bonuses together; overdue work scores like the 2-3 day band and wins its ties
            # by date (Matt, 2026-10-14: LAB04 and WeBWorK 4, closing the next day, lost to week-old revision steps).
            s += 1000 if 0 <= d <= 1 else 700 if d <= 3 else 500 if d <= 7 else 300 if d <= 14 else 100
        s += PRIO_SCORE.get(t.prio, 100)
        if t.when and t.when <= today:
            s += 100
        s += min(40 * rolled.get(t.id, 0), 200)
        t.score = s
    order = sorted(cands, key=task_order)
    selected, remaining, p3_h, warn = [], budget, 0.0, []

    def take(t):
        nonlocal remaining, p3_h
        selected.append(t)
        remaining -= t.est
        if t.prio == "P3":
            p3_h += t.est

    for t in order:                                    # events dated today
        if t.is_event and (t.when == today or t.due == today):
            take(t)
        elif t.is_event and t.when and t.when < today:
            warn.append(f"stale event still open: {t.name}")
    for t in order:                                    # work and habits, in the user's area order
        if t in selected or t.is_event:
            continue
        if t.prio == "P3" and p3_h + t.est > P3_CAP_H:
            continue
        if t.est <= remaining:
            take(t)
        elif t.due and (t.due - today).days <= 1:
            warn.append(f"OVER BUDGET — due {t.due:%b %-d} but no room: {t.name} ({fmt_h(t.est)})")
    rollover = [t for t in cands if t not in selected and not t.is_event and not t.is_habit
                and t.when and t.when <= today]
    return selected, rollover, warn, cands

def stuck(today, rollover, todos, state):
    """The to-dos in today's roll that had already rolled STUCK_AFTER times (docstring step 6), as (moves, flags).
    moves: [(to-do, its new day or "someday", rollovers so far)], which apply() makes and which then leave the roll.
    flags: [(to-do, rollovers counting today's, why it stays)], most rolled first; they still roll to tomorrow.
    Events, habits and anything tagged `pin` are never moved, and no deadline changes."""
    rolled, before = state.get("rolled", {}), state.get("stuck", {})
    next_mon, end = week_window(today, next_week=True)
    days = [today + dt.timedelta(days=i) for i in range(2, (end - today).days + 1)]   # tomorrow takes today's roll
    cap = {d: budget_for(d, state) for d in days}
    load = {d: sum(t.est for t in todos if t.when == d and t.lst not in ("Inbox", "Someday")) for d in days}
    moves, flags = [], []
    for t in sorted(rollover, key=task_order):
        n = rolled.get(t.id, 0)
        if n < STUCK_AFTER or t.is_event or t.is_habit:
            continue
        prior = before.get(t.id)
        stays = None                                     # why it stays in the daily plan ("" = its priority or deadline says so)
        if "pin" in t.tags:
            stays = "pinned"
        elif t.prio == "P1" or (t.due and (t.due - today).days <= STUCK_KEEP_DAYS):
            stays = ""
        elif prior and prior["to"] == "someday":
            stays = "back from Someday"                  # he brought it back by hand: never moved again
        elif prior and t.due:
            stays = f"moved on {dt.date.fromisoformat(prior['date']):%b %-d} and rolled again"
        elif prior or (t.prio == "P3" and not t.due):
            moves.append((t, "someday", n))
            continue
        else:
            tiers = ([[d for d in days if d < t.due], [d for d in days if d <= t.due]] if t.due
                     else [[d for d in days if d >= next_mon]])
            tiers = [x for x in tiers if x]
            if tiers:
                d = free_day(t, tiers, load, cap)
                if d is not None:
                    load[d] += t.est
                    moves.append((t, d, n))
                    continue
                stays = "no future day has room; split or defer explicitly"
            else:
                stays = "no day before its deadline"
        due = ("no deadline" if not t.due else f"overdue since {t.due:%b %-d}" if t.due < today
               else "due today" if t.due == today else f"due {t.due:%b %-d}")
        flags.append((t, n + 1, ", ".join(x for x in (t.prio or "no priority", fmt_h(t.est), due, stays) if x)))
    flags.sort(key=lambda f: -f[1])                      # stable: a tie keeps the roll's score order
    return moves, flags

def stuck_note(t, to, n, today):
    """The sentence a stuck move appends to the to-do's notes: when and why it moved, and what happens next."""
    why = f"Moved by the planner on {today:%a %b %-d}: it rolled {n} times without fitting the daily plan"
    if to == "someday":
        return why + ", so it is in Someday now. Give it a date, or move it to Anytime, to plan it again."
    return (why + f", so it waits until {to:%a %b %-d}. If it rolls again, "
            + ("it is listed in the brief for a decision." if t.due else "it goes to Someday."))

def apply(today, selected, rollover, state, todos, moves=()):
    ids_today = [t.id for t in selected if not t.id.startswith("new-") and t.when != today]
    ids_tmrw = [t.id for t in rollover if not t.id.startswith("new-")]
    moves = [m for m in moves if not m[0].id.startswith("new-")]
    if ids_today or ids_tmrw or moves:
        lines = ['tell application "Things3"', '  set theBase to current date', '  set time of theBase to 0']
        for i in ids_today:
            lines.append(f'  schedule (to do id "{i}") for theBase')
        for i in ids_tmrw:
            lines.append(f'  schedule (to do id "{i}") for (theBase + 1 * days)')
        for t, to, n in moves:                           # stuck (docstring step 6): append the note, then move it
            note = _as_text(stuck_note(t, to, n, today))
            lines += [f'  set oldNotes to notes of to do id "{t.id}"',
                      '  if oldNotes is "" then',
                      f'    set notes of to do id "{t.id}" to {note}',
                      '  else',
                      f'    set notes of to do id "{t.id}" to oldNotes & linefeed & linefeed & {note}',
                      '  end if',
                      f'  move (to do id "{t.id}") to list "Someday"' if to == "someday" else
                      f'  schedule (to do id "{t.id}") for (theBase + {(to - today).days} * days)']
        lines.append('end tell')
        osa("\n".join(lines))
    rolled = state.get("rolled", {})
    open_ids = {t.id for t in todos}
    rolled = {k: v for k, v in rolled.items() if k in open_ids}
    for i in ids_tmrw:
        rolled[i] = rolled.get(i, 0) + 1
    state["rolled"] = rolled
    moved = {k: v for k, v in state.get("stuck", {}).items() if k in open_ids}
    for t, to, n in moves:
        moved[t.id] = {"title": t.name, "date": today.isoformat(), "to": to if to == "someday" else to.isoformat(),
                       "rolled": n}
    state["stuck"] = moved
    state["last"] = {"date": today.isoformat(), "selected": [t.name for t in selected],
                     "rolled": [t.name for t in rollover]}
    save_state(state)

def save_state(state):
    """Write to a temporary file and rename it over the old one, so a crash mid-write never leaves half a file."""
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
    os.replace(tmp, STATE)

def plan_rows(selected, today, start):
    """The plan in printed order, one list per line: two or more lecture logs that can start at `start` (not the log of a
    lecture still to come today, see ready_at) share the first line, the rest follow by score."""
    logs = [t for t in selected if re.match(r"^Log \w+ lec \d+", t.name) and ready_at(t, today) <= start]
    logs = logs if len(logs) > 1 else []
    rest = sorted((t for t in selected if t not in logs), key=task_order)
    return ([logs] if logs else []) + [[t] for t in rest]

def ready_at(t, today):
    """When to-do t can start, in minutes after midnight: the end of its lecture for the log of a lecture held today,
    else 0."""
    m = re.match(r"^Log (\w+) lec (\d+)\b", t.name)
    if not m or m[1] not in term.COURSES or not term.COURSES[m[1]]["time"]:
        return 0
    held, n = held_today(m[1], today)
    return term.span(*term.COURSES[m[1]]["time"])[1] if held and int(m[2]) == n else 0

def clock(today, rows, now):
    """Start times, in the order to do them. A line is ready at once, except a lecture's log, which is ready when that
    lecture ends (ready_at). A line starts where the line before it ended (the first at `now`, minutes after midnight)
    or when it is ready, whichever is later, moved past any lecture, lab or exam it would overlap. The next line is the
    first in `rows` order that is ready by the time the first ready one (or, when none is, the soonest ready) could
    start. Events and habits take no clock time (an event has its own slot, a habit's is in its title).
    Returns ([(line, start minute or None)], [lines that would end after STUDY_END])."""
    slots, end = class_slots(today), term.to_min(STUDY_END)

    def minutes(row):
        return round(sum(t.est for t in row) * 60)

    def start_of(row, ready):
        start = max(now, ready)
        for a, b in slots:
            if start < b and start + minutes(row) > a:
                start = b
        return start
    pending = [(row, max(ready_at(t, today) for t in row)) for row in rows]
    kept, dropped = [], []
    while pending:
        first = next((p for p in pending if p[1] <= now), None) or min(pending, key=lambda p: p[1])
        row, ready = pending.pop(next(i for i, p in enumerate(pending) if p[1] <= start_of(*first)))
        if all(t.is_event or t.is_habit for t in row):
            kept.append((row, None))
            continue
        start = start_of(row, ready)
        if start + minutes(row) > end:
            dropped.append(row)
            continue
        kept.append((row, start))
        now = start + minutes(row)
    return kept, dropped

def cushions(today, budget, todos, state, factors):
    """One line per date in 1..CUSHION_DAYS days that has an exam, deliverable, paper or assignment (an admin date has
    no ladder and gets none), in date order. Its need counts all the work due before it, so it includes the needs of
    the lines above it: the estimates of every open course to-do due on or before that date, plus every ladder step
    still to come before it, whichever item the step is for. Free: the budgets from today (today's is `budget`) to the
    day before it, as if School had first claim on that capacity. When the need is more than the free hours, the line is a ⚠."""
    steps = [(k.date - dt.timedelta(days=left), planned_h(est, factors)) for k in term.key_dates()
             for left, (_, est) in term.LADDERS.get(k.kind, {}).items() if 0 < left < (k.date - today).days]
    items = {}
    for k in term.key_dates():
        if k.kind in term.LADDERS and 0 < (k.date - today).days <= CUSHION_DAYS:
            items.setdefault(k.date, []).append(f"{PROJECT_OF[k.course]} {k.name}")
    lines = []
    for d in sorted(items):
        need = sum(t.est for t in todos if is_school(t) and t.due and t.due <= d)
        need = round(need + sum(h for day, h in steps if day < d), 2)
        free = 0.0
        for i in range((d - today).days):
            day = today + dt.timedelta(days=i)
            b = budget if i == 0 else budget_for(day, state)
            free += b
        names, one = " and ".join(items[d]), len(items[d]) == 1
        if need > free:
            lines.append(f"⚠ {names} {'has' if one else 'have'} {need:g}h of work before {d:%a %b %-d} but only {free:g}h free")
        else:
            lines.append(f"Cushion: {names} {'has' if one else 'have'} {need:g}h of work before {'it' if one else 'them'}, {free:g}h free")
    return lines

def time_check(today, state, done):
    """The to-do completed yesterday to ask "how long did it take?" about, or None. done = completed(day=yesterday). Only
    to-dos with an estimate tag, no recorded time and no habit title count. The day's pick comes from the next
    estimate tag after the one asked last, so every tag collects samples; a re-run the same day asks the same."""
    timed, by_tag = state.get("actuals", {}), {}
    for t, _ in sorted(done, key=lambda r: r[0].name):
        if t.est_tag not in (None, "event") and t.name not in timed and not t.is_habit:
            by_tag.setdefault(t.est_tag, []).append(t.name)
    last = state.get("time_check", {})
    if last.get("date") == today.isoformat() and last["title"] in by_tag.get(last["tag"], []):
        return last["title"]
    sizes = [k for k in EST if k != "event"]
    i = sizes.index(last["tag"]) + 1 if last else 0
    tag = next((s for s in sizes[i:] + sizes[:i] if s in by_tag), None)
    if tag is None:
        return None
    state["time_check"] = {"date": today.isoformat(), "tag": tag, "title": by_tag[tag][0]}
    return by_tag[tag][0]

def record_actuals(pairs, state, dry):
    """--actual "TITLE=45m": store how long each completed to-do took, with its estimate tag and completion date (the
    latest, when several share the title), under state["actuals"] keyed by title. Every pair is checked first, so a
    bad one stops the run with nothing recorded."""
    checked = []
    for pair in pairs:
        title, _, took = pair.rpartition("=")
        title = title.strip()
        m = re.fullmatch(r"(?:(\d+(?:\.\d+)?)h)?(?:(\d+)m)?", took.strip())
        if not title or not m or not any(m.groups()):
            raise SystemExit(f'--actual takes "TITLE=45m" (or 2h, 1.5h, 1h30m), got {pair!r}')
        found = completed(title=title)
        if not found:
            raise SystemExit(f"no completed to-do is titled exactly {title!r}: tick it in Things3 first, or copy its title")
        t, day = max(found, key=lambda r: r[1])
        if t.est_tag in (None, "event"):
            raise SystemExit(f"{title!r} has no estimate tag (15m/30m/1h/2h/3h), so there is nothing to compare it with")
        checked.append((title, t.est_tag, round(float(m[1] or 0) * 60 + int(m[2] or 0)), day))
    actuals = state.setdefault("actuals", {})
    for title, tag, minutes, day in checked:
        actuals[title] = {"est": tag, "min": minutes, "date": day.isoformat()}
        print(f"recorded: {title} took {minutes}m against {tag}")
    factors, counts = est_factors(state), {}
    for a in actuals.values():
        counts[a["est"]] = counts.get(a["est"], 0) + 1
    for tag in (k for k in EST if k in counts):
        print(f"- {tag}: {counts[tag]} timed, " + (f"planned as {tag} ×{round(factors[tag], 2):g}" if tag in factors
                                                     else f"scaling starts at {MIN_SAMPLES}"))
    if not dry:
        save_state(state)

# ---- weekly mode ---------------------------------------------------------------------------------
def week_window(today, next_week=False):
    """Tomorrow through the coming Sunday (on a Sunday: the whole next week).
    next_week=True: the coming Monday through its Sunday, whatever day it is."""
    start = today + dt.timedelta(days=1)
    if next_week:
        start = today + dt.timedelta(days=(MON - today.weekday()) % 7 or 7)
    return start, start + dt.timedelta(days=6 - start.weekday())

def budget_for(d, state):
    """A date's hour budget: the --budget set for it, else its weekday's, times LIGHT_EVE the day before an exam."""
    return state.get("budget", {}).get(d.isoformat(), BUDGET_H[d.weekday()] * (LIGHT_EVE if exams_on(d + dt.timedelta(days=1)) else 1))

def day_weight(load, d):
    """How full day d looks when choosing a day: its load, plus WEEKEND_PENALTY_H on a weekend so weekdays fill first."""
    return load[d] + (WEEKEND_PENALTY_H if d.weekday() >= SAT else 0)

def free_day(t, tiers, load, cap):
    """The weekly planner's day for t: in the first tier of days with room for it, its project's first rhythm day with
    room, else the lightest day with room. None when no day in any tier has room."""
    for tier in tiers:
        fits = [d for d in tier if load[d] + t.est <= cap[d]]
        for wd in RHYTHM.get(t.project or t.area, []):
            d = next((d for d in fits if d.weekday() == wd), None)
            if d:
                return d
        if fits:
            return min(fits, key=lambda d: (day_weight(load, d), d))
    return None

def plan_week(today, todos, state, next_week=False):
    """Place next week's work on days. Weekly owns when-dates, daily owns Today/Tomorrow:
    - items already dated inside the window are load; events, WEEKLY instances, ladder steps and
      anything tagged `pin` never move; today's list and anything dated outside the window are left alone;
    - undated items due in the window (+WEEK_HORIZON) and undated P1 items get a day, and a dated item
      that no longer fits its day is re-placed: keep a hand-set day if it fits, else the project's rhythm
      day, else the lightest day (weekdays first), all before the deadline (a day of buffer when possible);
    - a day that still overflows is reported, not silently overbooked.
    Returns (days, cap, load, on_day, changes[(todo, old_when, new_when)], warnings)."""
    start, end = week_window(today, next_week)
    days = [start + dt.timedelta(days=i) for i in range((end - start).days + 1)]
    cap = {d: budget_for(d, state) for d in days}
    load = {d: 0.0 for d in days}
    on_day = {d: [] for d in days}
    pinned_titles = {w["title"].format(d=d) for w in WEEKLY for d in days if d.weekday() == w["day"]}
    horizon_end = end + dt.timedelta(days=WEEK_HORIZON)
    movable = []
    for t in todos:
        if t.lst in ("Inbox", "Someday"):
            continue
        pinned = t.is_event or t.name in pinned_titles or "pin" in t.tags or re.match(r"^T-\d+ ", t.name)
        if t.when and t.when <= today:                       # today's plan (or rolled): the daily run's domain
            continue
        in_window = t.when is not None and start <= t.when <= end
        if pinned:
            if in_window:
                load[t.when] += t.est; on_day[t.when].append(t)
            continue
        due_in = t.due is not None and start <= t.due <= horizon_end
        undated_must = t.when is None and t.prio == "P1"
        if in_window or (t.when is None and (due_in or undated_must)):   # a date outside the window is left alone
            movable.append(t)
    movable.sort(key=lambda t: (area_rank(t), t.due or dt.date.max, -PRIO_SCORE.get(t.prio, 100), -t.est, t.name))
    changes, warn = [], []
    for t in movable:
        tiers = [[d for d in days if d < t.due], [d for d in days if d <= t.due]] if t.due else [days]
        tiers = [x for x in tiers if x]
        keep = t.when if (t.when in days) else None
        if not tiers:                                        # due before the window: daily's problem
            if keep:
                load[keep] += t.est; on_day[keep].append(t)
            continue
        if keep and load[keep] + t.est <= cap[keep] and any(keep in x for x in tiers):
            chosen = keep
        else:
            chosen = free_day(t, tiers, load, cap)
        if chosen is None:                                   # nothing fits: least-loaded allowed day, flagged
            tier = tiers[0]
            chosen = keep if keep in tier else min(tier, key=lambda d: (day_weight(load, d), d))
            warn.append(f"OVER BUDGET {chosen:%a %b %-d}: {short(t.name, 40)} ({fmt_h(t.est)}) has no room before "
                        + (f"{t.due:%b %-d}" if t.due else "the weekend"))
        load[chosen] += t.est; on_day[chosen].append(t)
        if chosen != t.when:
            changes.append((t, t.when, chosen))
    return days, cap, load, on_day, changes, warn

def apply_week(today, changes, state):
    lines = ['tell application "Things3"', '  set theBase to current date', '  set time of theBase to 0']
    for t, _old, new in changes:
        k = (new - today).days                       # today is the real today: a real run refuses --date
        lines.append(f'  schedule (to do id "{t.id}") for (theBase {"+" if k >= 0 else "-"} {abs(k)} * days)')
    lines.append('end tell')
    if changes:
        osa("\n".join(lines))
    state["week"] = {"date": today.isoformat(),
                     "moved": [f"{t.name} {o:%b %-d}→{n:%b %-d}" if o else f"{t.name} →{n:%b %-d}" for t, o, n in changes]}
    save_state(state)

def short(name, n=30):
    """Brief-friendly title: drop parentheticals and ' — …' / ' · locks …' tails, cut at a word."""
    x = re.sub(r"\s*\([^)]*\)", "", name)
    x = re.split(r" — | · locks ", x)[0].strip()
    if len(x) <= n:
        return x
    cut = x[:n].rsplit(" ", 1)[0]
    return (cut if len(cut) >= n // 2 else x[:n]) + "…"

def print_week(days, cap, load, on_day, changes, warn, dry):
    total_l, total_c = sum(load.values()), sum(cap.values())
    print(f"**Week ahead — {total_l:g} of {total_c:g} h** ({days[0]:%a %b %-d} → {days[-1]:%a %b %-d})"
          + ("  (DRY RUN)" if dry else ""))
    for d in days:
        items = sorted(on_day[d], key=task_order)
        names = [short(t.name) for t in items if not t.is_event]
        ev = [short(t.name) for t in items if t.is_event]
        shown = " · ".join(names[:3]) + (f" (+{len(names) - 3})" if len(names) > 3 else "")
        flag = " ⚠" if load[d] > cap[d] else ""
        print(f"- {d:%a %-d} · {load[d]:g}/{cap[d]:g} h{flag}" + (f" · {shown}" if shown else " · —")
              + (f" · event: {'; '.join(ev)}" if ev else ""))
    moved = [(t, o, n) for t, o, n in changes if o]
    placed = [(t, n) for t, o, n in changes if not o]
    if moved:
        print(f"- moved {len(moved)}: " + "; ".join(f"{short(t.name, 26)} {o:%a}→{n:%a}" for t, o, n in moved[:4])
              + (" …" if len(moved) > 4 else ""))
    if placed:
        print(f"- placed {len(placed)} undated P1: " + "; ".join(f"{short(t.name, 26)} →{n:%a}" for t, n in placed[:4])
              + (" …" if len(placed) > 4 else ""))
    for w in warn:
        print(f"- ⚠ {w}")

def print_stuck(moves, flags):
    """The Stuck block: the flagged to-dos that need his decision, most rolled first, then one line counting the moves
    (each one also has an auto line)."""
    if not (moves or flags):
        return
    print(f"**Stuck** (rolled {STUCK_AFTER}× or more: split, defer or drop)")
    for t, n, why in flags[:STUCK_SHOW]:
        print(f"- {t.where()} · {t.name[:80]} · rolled {n}× · {why}")
    rest = flags[STUCK_SHOW:]
    if rest:
        lo, hi = rest[-1][1], rest[0][1]
        print(f"- +{len(rest)} more, rolled {lo}×" + (f" to {hi}×" if hi != lo else ""))
    later = sum(1 for _, to, _ in moves if to != "someday")
    parts = [f"{later} to a later day" if later else "", f"{len(moves) - later} to Someday" if len(moves) > later else ""]
    if moves:
        print(f"- Moved out of the daily plan: {' and '.join(p for p in parts if p)}, each named in an auto line")

def print_day(today, budget, kept, rollover, warn, cands, todos, eve, factors, auto, state, dry, moves=(), flags=()):
    """The brief's Plan today block, down to First thing tomorrow; main prints the Time check line after it."""
    used = sum(t.est for row, _ in kept for t in row)
    print(f"**Plan today — {used:g} of {budget:g} h**{'  (DRY RUN)' if dry else ''}")
    if eve:
        print(f"- {' and '.join(f'{PROJECT_OF[k.course]} {k.name}' for k in eve)} {'is' if len(eve) == 1 else 'are'} "
              f"tomorrow, so today plans {fmt_h(budget)} instead of {fmt_h(BUDGET_H[today.weekday()])}.")
    if factors:
        print("- Scaled by your actual times: " + ", ".join(
            f"{tag} ×{round(f, 2):g}" for tag, f in sorted(factors.items(), key=lambda x: EST[x[0]])))
    for row, start in kept:
        at = f"{start // 60:02d}:{start % 60:02d} " if start is not None and any(t.prio == "P1" for t in row) else ""
        if len(row) > 1:                                  # several lecture logs, one line
            late = [t for t in row if t.due and t.due < today]
            print(f"- {at}[{fmt_h(sum(t.est for t in row))}] Log {len(row)} lectures · " +
                  " · ".join(re.sub(r"^Log (\w+) lec (\d+) \((.*?)\).*", r"\1 lec \2 (\3)", t.name) for t in row) +
                  (f" · {len(late)} overdue" if late else " · due today"))
            continue
        t = row[0]
        due = ("" if not t.due else " · due today" if t.due == today else
               f" · OVERDUE since {t.due:%b %-d}" if t.due < today else f" · due {t.due:%b %-d}")
        tag = "event" if t.is_event else fmt_h(t.est)
        print(f"- {at}[{tag}] {t.where()} · {t.name[:80]}{due}")
    if rollover:
        print("**Rolled to tomorrow**")
        for t in rollover:
            n = state.get("rolled", {}).get(t.id, 0)
            print(f"- {t.where()} · {t.name[:80]}" + (f" · rolled {n}×" if n else ""))
    print_stuck(moves, flags)
    need = [t for t in cands if not t.est_tag or not t.prio]
    if need:
        print("**Needs an estimate/priority tag** (15m/30m/1h/2h/3h + P1/P2/P3)")
        for t in need:
            print(f"- {t.where()} · {t.name[:80]}")
    loose = sorted({t.project for t in todos if t.project and not t.area and area_rank(t) == 4 and t.lst != "Inbox"})
    if loose:                            # ranked last (other) until filed, so Career work there would rank below Personal
        print("**Needs an area** (projects ranked as other until filed under Career, Personal or UBC in Things3)")
        for name in loose:
            print(f"- {name}")
    inbox = [t for t in todos if t.lst == "Inbox"]
    if inbox:
        print(f"**Inbox: {len(inbox)} to file** — " + "; ".join(t.name[:40] for t in inbox))
    for w in warn:
        print(f"- ⚠ {w}")
    for c in cushions(today, budget, todos, state, factors):
        print(f"- {c}")
    for l in auto:
        print(f"- auto: {l}")
    if rollover:
        print(f"- First thing tomorrow: {rollover[0].where()} · {rollover[0].name[:80]}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    ap.add_argument("--budget", type=float)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-lectures", action="store_true", help="skip the automatic to-dos (lectures, ladder steps, habits, readings, weekly)")
    ap.add_argument("--no-ladder", action="store_true", help="alias of --no-lectures")
    ap.add_argument("--no-links", action="store_true", help="skip attaching links.md URLs to to-do notes")
    ap.add_argument("--seed", action="store_true", help="pre-create every ASIA 250 watch+quiz to-do for the term")
    ap.add_argument("--week", action="store_true", help="weekly mode: place next week's work on days (Sundays, 'plan my week')")
    ap.add_argument("--next-week", action="store_true", help="with --week: plan the coming Mon→Sun even if today isn't Sunday")
    ap.add_argument("--actual", action="append", metavar='"TITLE=45m"', help="record how long a completed to-do really took (repeatable); plans nothing")
    a = ap.parse_args()
    if a.date and not a.dry_run:
        ap.error("--date needs --dry-run: Things3 schedules relative to the real today, so a real run for another date would misplace to-dos")
    now = dt.datetime.now().astimezone()
    today = dt.date.fromisoformat(a.date) if a.date else now.date()
    global RANK_DAY
    RANK_DAY = today
    state = load_state()
    if a.actual:
        record_actuals(a.actual, state, a.dry_run)
        return
    overrides = state.setdefault("budget", {})          # per-date budget set with --budget (sticks for that date)
    if a.budget is not None and not a.dry_run:
        overrides[today.isoformat()] = a.budget
    budget = a.budget if a.budget is not None else budget_for(today, state)
    eve = [] if a.budget is not None or today.isoformat() in overrides else exams_on(today + dt.timedelta(days=1))
    todos = dump()
    auto, register = ([], []) if (a.no_lectures or a.no_ladder) else ensure_auto_todos(today, todos, a.dry_run, state, seed=a.seed)
    if auto and not a.dry_run:
        todos = dump()            # re-read so the new to-dos carry real ids
    if not a.dry_run:             # remember our to-dos by id so one he ticks by hand stays closed
        ids = {t.name: t.id for t in todos}
        state.setdefault("auto", {}).update({n: ids[n] for n in register if n in ids})
    linked = [] if a.no_links else attach_links(todos, a.dry_run)
    if linked:
        auto.append(f"links added to {len(linked)} to-do(s): " + "; ".join(linked[:6]) + (" …" if len(linked) > 6 else ""))
    factors = est_factors(state)
    for t in todos:                                       # a tag timed often enough plans as tag × its factor
        if t.est_tag in factors:
            t.est = planned_h(t.est_tag, factors)
    if a.week:
        for t in todos:                                   # score for the day-line ordering only
            t.score = (1000 if t.due and (t.due - today).days <= 7 else 0) + PRIO_SCORE.get(t.prio, 100)
        days, cap, load, on_day, changes, wwarn = plan_week(today, todos, state, a.next_week)
        if not a.dry_run:
            apply_week(today, changes, state)
        print_week(days, cap, load, on_day, changes, wwarn, a.dry_run)
        for l in auto:
            print(f"- auto: {l}")
        return
    selected, rollover, warn, cands = plan(today, budget, todos, state)
    start = term.to_min(DAY_START)
    if not a.date:                                        # planning the real today: nothing starts before now
        start = max(start, -(-(now.hour * 60 + now.minute) // 15) * 15)
    kept, dropped = clock(today, plan_rows(selected, today, start), start)
    for row in dropped:                                   # no time left before STUDY_END: the line leaves today's plan
        for t in row:
            selected.remove(t)
            if t.when and t.when <= today:                # it was in Today: it rolls like any other item that did not fit
                rollover.append(t)
    rollover.sort(key=task_order)
    moves, flags = stuck(today, rollover, todos, state)   # docstring step 6: a move leaves the roll
    dest = {t.id: to for t, to, _ in moves}
    for t, to, n in moves:
        rollover.remove(t)
        auto.append(f"{'moved to Someday' if to == 'someday' else f'deferred to {to:%a %b %-d}'}: {t.name[:80]} "
                    f"(rolled {n}×)")
    for row in dropped:                                   # the 22:30 warnings, after stuck() so each names where it went
        tos = [dest[t.id] for t in row if t.id in dest]
        where = ("so it goes to Someday" if "someday" in tos else f"so it is deferred to {min(tos):%a %b %-d}" if tos
                 else "so it moves to tomorrow" if any(t in rollover for t in row) else "so it is not planned today")
        warn.append(f"{'; '.join(short(t.name, 40) for t in row)} ({fmt_h(sum(t.est for t in row))}) would end after "
                    f"{STUDY_END}, {where}")
    if not a.dry_run:
        apply(today, selected, rollover, state, todos, moves)
    print_day(today, budget, kept, rollover, warn, cands, todos, eve, factors, auto, state, a.dry_run, moves, flags)
    check = time_check(today, state, completed(day=today - dt.timedelta(days=1)))   # after apply: a failure here leaves the plan in place
    if check:
        print(f"- Time check: how long did {check} take?")
    if not a.dry_run:
        save_state(state)

if __name__ == "__main__":
    main()
