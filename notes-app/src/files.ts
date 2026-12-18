// Every markdown file in the workspace, pulled in through Vite's glob imports.
// Files load as raw text; Vite hot-reloads the app when any of them changes.

import type { CourseTab } from './routes'
import { afterDash, firstHeading, parseQuestions, type Question } from './markdown'
import { questionId } from './stats'

type Loader = () => Promise<string>

const raw = {
  ...import.meta.glob('../../ledger.md', { query: '?raw', import: 'default' }),
  ...import.meta.glob('../../links.md', { query: '?raw', import: 'default' }),
  ...import.meta.glob('../../GOALS.md', { query: '?raw', import: 'default' }),
  ...import.meta.glob('../../TOPICS.md', { query: '?raw', import: 'default' }),
  ...import.meta.glob('../../courses/**/*.md', { query: '?raw', import: 'default' }),
  // Morning briefs contain private mail and planning details. Only the local dev server includes them;
  // Vite removes this branch and its imports from every production build, even when ignored files exist locally.
  ...(import.meta.env.DEV ? import.meta.glob('../../routines/runs/*.md', { query: '?raw', import: 'default' }) : {}),
} as Record<string, Loader>

/** Workspace-relative path → loader, e.g. "courses/STAT251/00-syllabus.md". */
export const files: Record<string, Loader> = Object.fromEntries(
  Object.entries(raw).map(([k, v]) => [k.replace(/^(\.\.\/)+/, ''), v]),
)

export type Texts = Record<string, string>

/** Everything the site loads before it shows a page. */
export interface Loaded {
  /** Every file's text, by workspace-relative path. */
  texts: Texts
  /** routines/quiz-state.json; null where there is none (the deployed site) or it does not parse. */
  quiz: QuizState | null
  /** routines/review-plan.json's text (the Review page's queue, written by quiz_pick.py); null where there is none. */
  reviewPlan: string | null
  /** A bank question's history, by course and question text (Question.question), through its id: the **Id:** stamp,
   *  else the hash the quiz scripts give an unstamped one. */
  historyOf: (course: string, q: Question) => QuizHistory | undefined
}

let allCache: Promise<Loaded> | null = null
/**
 * Load every file (a few dozen small ones) and the quiz history once, and work out the quiz id of every bank question;
 * cached for the page lifetime. The ids are ready before any page renders, so a question bank draws its Weak and Not
 * asked lists in its first render and a reload puts the scroll position back where it was.
 */
export function loadAll(): Promise<Loaded> {
  if (!allCache) allCache = load()
  return allCache
}

async function load(): Promise<Loaded> {
  const [pairs, quiz, reviewPlan] = await Promise.all([
    Promise.all(Object.entries(files).map(async ([p, read]) => [p, await read()] as const)),
    loadQuizState(),
    Object.values(planRaw)[0]?.().catch(() => null) ?? Promise.resolve(null),
  ])
  const texts: Texts = Object.fromEntries(pairs)
  const ids = new Map<string, string>()
  const key = (course: string, question: string) => `${course}|${question}`
  await Promise.all(Object.entries(texts).flatMap(([p, text]) => {
    const course = /^courses\/([^/]+)\/02-questions\.md$/.exec(p)?.[1]
    if (!course) return []
    return parseQuestions(text).flatMap((g) => g.questions)
      .map(async (q) => { ids.set(key(course, q.question), q.stamp || await questionId(course, q.question)) })
  }))
  return {
    texts,
    quiz,
    reviewPlan,
    historyOf: (course, q) => {
      // By the question's own stamp first: two stamped questions can share a prose stem (they differ only in a code
      // block), and the text key would give both the second one's history.
      const id = q.stamp || ids.get(key(course, q.question))
      return id === undefined ? undefined : quiz?.questions[id]
    },
  }
}

export interface Entry { path: string; label: string }
/** `prepared`: lecture pages staged before he studied them (`lectures/_NN-…`), kept apart from the logged ones. */
export interface Course { code: string; main: Entry[]; lectures: Entry[]; readings: Entry[]; prepared: Entry[] }
export interface Tree { courses: Course[]; runs: Entry[] }

export const PHIL385_EXAM_4_MOCK = 'courses/PHIL385/08-exam-4-mock.md'

const MAIN: [string, string][] = [
  ['00-syllabus.md', 'Syllabus'],
  ['03-logistics.md', 'Logistics'],
  ['01-topics.md', 'Topics'],
  ['09-final-review.md', 'Final review'],
  ['02-questions.md', 'Question bank'],
  ['04-ask-kraal.md', 'Ask Kraal'],
  ['05-exam-review.md', 'Exam review'],
  ['07-exam-4-summary.md', 'Exam 4 summary'],
  ['08-exam-4-mock.md', 'Exam 4 mock'],
  ['10-practice-final-2.md', 'Practice final 2'],
  ['11-practice-final-2-solutions.md', 'Practice final 2 solutions'],
  ['12-practice-final-3.md', 'Practice final 3'],
  ['13-practice-final-3-solutions.md', 'Practice final 3 solutions'],
  ['14-final-cheat-sheet.md', 'Final cheat sheet'],
  ['06-cheat-sheet.md', 'Cheat sheet'],
]

/** Which course tab each main file sits under: study content, reference material, or progress. */
const MAIN_TAB: Record<string, CourseTab> = {
  '02-questions.md': 'study', '05-exam-review.md': 'study', '06-cheat-sheet.md': 'study',
  '07-exam-4-summary.md': 'study', '08-exam-4-mock.md': 'study', '09-final-review.md': 'study',
  '10-practice-final-2.md': 'study', '11-practice-final-2-solutions.md': 'study',
  '12-practice-final-3.md': 'study', '13-practice-final-3-solutions.md': 'study',
  '14-final-cheat-sheet.md': 'study',
  '00-syllabus.md': 'materials', '03-logistics.md': 'materials', '04-ask-kraal.md': 'materials',
  '01-topics.md': 'progress',
}
export const mainTab = (path: string): CourseTab => MAIN_TAB[path.slice(path.lastIndexOf('/') + 1)] ?? 'materials'

/** A lecture file's first number: "lectures/05-06-crop…" → 5, "lectures/_08-pure…" → 8; Infinity when it has none. */
export function lectureNumber(path: string): number {
  const m = /\/_?(\d+)[^/]*$/.exec(path)
  return m ? +m[1] : Infinity
}

/** "01-02-ch1-data-types-displays.md" → "01–02 · ch1 data types displays"; "crop-rotation.md" → "crop rotation" */
function prettyLecture(name: string): string {
  const s = name.replace(/\.md$/, '')
  const m = /^(\d+(?:-\d+)?)-(.*)$/.exec(s)
  return m ? `${m[1].replace('-', '–')} · ${m[2].replace(/-/g, ' ')}` : s.replace(/-/g, ' ')
}

export function buildTree(): Tree {
  const courses = new Map<string, Course>()
  const course = (code: string): Course => {
    let c = courses.get(code)
    if (!c) { c = { code, main: [], lectures: [], readings: [], prepared: [] }; courses.set(code, c) }
    return c
  }
  const runs: Entry[] = []

  for (const p of Object.keys(files)) {
    let m = /^courses\/([^/]+)\/([^/]+\.md)$/.exec(p)
    if (m) {
      const label = MAIN.find(([f]) => f === m![2])?.[1]
      if (label) course(m[1]).main.push({ path: p, label })
      continue
    }
    // Staged pages (`_NN-…`, `_<slug>`) are not logged yet: a lecture one is a study page prepared before he studied
    // it, listed apart as prepared; any other stays out of the tree.
    m = /^courses\/([^/]+)\/(lectures|readings)\/([^/]+\.md)$/.exec(p)
    if (m) {
      if (m[3].startsWith('_')) {
        if (m[2] === 'lectures' && /^_\d/.test(m[3])) course(m[1]).prepared.push({ path: p, label: prettyLecture(m[3].slice(1)) })
        continue
      }
      if (m[2] === 'lectures') course(m[1]).lectures.push({ path: p, label: prettyLecture(m[3]) })
      else course(m[1]).readings.push({ path: p, label: 'reading · ' + prettyLecture(m[3]) })
      continue
    }
    m = /^routines\/runs\/([^/]+)\.md$/.exec(p)
    if (m) runs.push({ path: p, label: m[1] })
  }

  const order = (path: string) => MAIN.findIndex(([f]) => path.endsWith('/' + f))
  for (const c of courses.values()) {
    c.main.sort((a, b) => order(a.path) - order(b.path))
    const byNumber = (a: Entry, b: Entry) => lectureNumber(a.path) - lectureNumber(b.path) || a.path.localeCompare(b.path)
    c.lectures.sort(byNumber)
    c.prepared.sort(byNumber)
    c.readings.sort((a, b) => a.path.localeCompare(b.path))
  }
  runs.sort((a, b) => b.label.localeCompare(a.label))

  return {
    courses: [...courses.values()].sort((a, b) => a.code.localeCompare(b.code)),
    runs: runs.slice(0, 10),
  }
}

/** "Introductory Probability" from the course syllabus's title line; '' when there is no syllabus. */
export function courseName(code: string, all: Texts): string {
  const syllabus = all[`courses/${code}/00-syllabus.md`]
  return syllabus ? afterDash(firstHeading(syllabus) ?? '') : ''
}

/** The course whose main file (syllabus, topics, …, Ask Kraal) `path` is: those pages get the course header and tabs. */
export function mainFileCourse(path: string): string | null {
  const m = /^courses\/([^/]+)\/([^/]+\.md)$/.exec(path)
  return m && MAIN.some(([f]) => f === m[2]) ? m[1] : null
}

/** Syllabus, topics, question bank and logistics: the course header already names these pages, so the viewer drops
 *  their H1. The other tabs keep theirs (an exam review's H1 carries the exam's time and room). */
export function titledByHeader(path: string): boolean {
  return /^courses\/[^/]+\/0[0-3]-[a-z]+\.md$/.test(path)
}

export function courseOf(path: string): string | null {
  const m = /^courses\/([^/]+)\//.exec(path)
  return m ? m[1] : null
}

/** Human label for any known path. */
export function labelFor(path: string, tree: Tree): string {
  if (path === 'ledger.md') return 'Ledger'
  if (path === 'links.md') return 'Links'
  if (path === 'GOALS.md') return 'Goals'
  if (path === 'TOPICS.md') return 'Topic list'
  for (const c of tree.courses) {
    const e = [...c.main, ...c.lectures, ...c.readings, ...c.prepared].find((x) => x.path === path)
    if (e) return e.label
  }
  const r = tree.runs.find((x) => x.path === path)
  if (r) return `Brief ${r.label.replace(/-morning.*$/, '')}`
  return path.split('/').pop() ?? path
}

/** Resolve a relative markdown link against the directory of the current file; a `#section` stays on the end. */
export function resolveRelative(fromPath: string, href: string): string {
  const [file, anchor] = href.split('#')
  const parts = fromPath.split('/').slice(0, -1)
  for (const seg of file.split('/')) {
    if (seg === '..') parts.pop()
    else if (seg && seg !== '.') parts.push(seg)
  }
  return parts.join('/') + (anchor ? '#' + anchor : '')
}

export const hrefFor = (path: string) => `#/${path}`

// ---- quiz history (routines/quiz-state.json, written by the quiz-me skill) ----------------

/** What quiz_grade.py stores beside a grade when it was given: the confidence before the answer (1 guess, 2 think so,
 *  3 sure) and the cause of a miss. His wrong answers and why he was sure stay in the git-ignored quiz-private.json. */
interface QuizExtra { conf?: 1 | 2 | 3; cause?: 'concept' | 'forgot' | 'misread' | 'careless' | 'slow' }
/** One question's history: `[date, grade]`, or `[date, grade, extra]` when there was more to store. */
export interface QuizHistory {
  course: string; topic: string; history: ([string, string] | [string, string, QuizExtra])[]
  /** Set when the question left the bank: why. Its history is kept. */
  retired?: string
}
export interface QuizState { questions: Record<string, QuizHistory>; sessions: unknown[] }

const quizRaw = import.meta.glob('../../routines/quiz-state.json', { query: '?raw', import: 'default' }) as Record<string, Loader>
const planRaw = import.meta.glob('../../routines/review-plan.json', { query: '?raw', import: 'default' }) as Record<string, Loader>

async function loadQuizState(): Promise<QuizState | null> {
  const load = Object.values(quizRaw)[0]
  if (!load) return null
  try { return JSON.parse(await load()) as QuizState } catch (e) { console.error('routines/quiz-state.json could not be loaded or parsed; quiz history is not shown', e); return null }
}
