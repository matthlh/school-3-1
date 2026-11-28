// Finals review: the plain-language review page of each course that has a final, and Today's panel that lists them.
import { files, hrefFor } from './files'
import { courseLabel, type Deadline } from './markdown'
import { examName } from './examScope'
import { hrefExam } from './routes'
import { daysBetween, formatDate } from './dates'
import { toneStyle } from './tone'

/** The file name every course's final review page goes by; files.ts gives it a card on the course's Study tab. */
const FINAL_REVIEW = '09-final-review.md'

/** The review page for a final exam in the term calendar; null for any other row and for a course with no page. */
export function finalReviewPath(exam: Deadline): string | null {
  if (!exam.exam || examName(exam) !== 'Final') return null
  const path = `courses/${exam.course}/${FINAL_REVIEW}`
  return path in files ? path : null
}

const when = (n: number) => (n === 0 ? 'today' : n === 1 ? 'tomorrow' : `in ${n} days`)

/**
 * Today's Finals review panel: each final still ahead that has a review page, in the term calendar's date order, with
 * its date and time, the review page, and the exam's prep page (scoped practice and weak topics). Nothing once the
 * last final has passed.
 */
export function FinalsReview({ items, today }: { items: Deadline[]; today: string }) {
  const finals = items.flatMap((d) => {
    const path = d.date >= today ? finalReviewPath(d) : null
    return path ? [{ d, path }] : []
  })
  if (finals.length === 0) return null
  return (
    <section className="panel finals">
      <div className="panel-head"><span>Finals review</span><span className="sub">in plain words</span></div>
      <ul className="finals-list">
        {finals.map(({ d, path }) => (
          <li key={d.course + d.date} style={toneStyle(d.course)}>
            <span className="chip tone">{courseLabel(d.course)}</span>
            <span className="date">
              {d.approx ? '~' : ''}{formatDate(d.date)}{d.time ? `, ${d.time}` : ''}
              <span className="rel"> · {when(daysBetween(today, d.date))}</span>
            </span>
            <span className="links">
              <a className="btn main" href={hrefFor(path)}>Final review</a>
              <a className="btn" href={hrefExam(d.course, d.date)}>Practice</a>
            </span>
          </li>
        ))}
      </ul>
    </section>
  )
}
