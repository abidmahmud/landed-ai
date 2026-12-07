# Product brief

## Problem

International students in Germany face two deadlines at once: finish the degree, then find a qualified job before their permission to stay runs out. The information they need is spread across job boards, university pages, city offices, and long official guides in German. Generic chatbots answer visa questions confidently but without sources, which is risky.

## Who it is for

**Primary user: Priya, 26, master's student in Germany (fictional persona).**
Priya studies AI, speaks good English and basic German, and graduates in 9 months. Priya wants a job as a junior ML engineer and needs to understand which permit to switch to after graduation, and has about 30 minutes a day for job hunting.

## What Landed does

### Core (in scope for the 26-week plan)

1. **CV upload and parsing:** turn a PDF CV into structured skills, experience, and education.
2. **Job matching:** score job ads against the CV, rank them, and explain the skill gap in plain language.
3. **Visa and paperwork Q&A:** answer questions using official guides only, with citations to the source page and a "not legal advice" note.
4. **Application tracker:** save jobs, record application status, and set deadlines.
5. **Reminders and alerts:** new matching jobs and upcoming deadlines, on web and mobile.
6. **Fit-scoring model:** a model trained in this project that predicts how well a job fits a CV.

### Stretch goals (only if time allows)

- A map of jobs and offices near the user, with commute times.
- A cover-letter agent that drafts a tailored letter for a saved job.

### Not doing

- Giving legal advice or filling in official forms for the user.
- Scraping job sites whose terms forbid it.
- Storing real CVs of other people in the public repo.

## User stories

Format: *As a [user], I want [action], so that [benefit].* Each story lists how we know it is done (acceptance criteria).

**US-1 Sign up and log in**
As a student, I want an account, so that my CV and saved jobs stay private to me.
- Done when: I can sign up with email and password, log in, and log out; another user cannot see my data.

**US-2 Upload a CV**
As a student, I want to upload my CV as a PDF, so that Landed knows my skills.
- Done when: the upload accepts PDFs up to 5 MB, shows the extracted skills, and lets me correct them.

**US-3 See matching jobs**
As a student, I want a ranked list of jobs that fit my CV, so that I spend time only on realistic applications.
- Done when: each job shows a fit score from 0 to 100 and the top three reasons for the score.

**US-4 Understand my skill gap**
As a student, I want to see which skills a job asks for that I lack, so that I know what to learn next.
- Done when: the gap is listed in plain language with at least one suggested next step per missing skill.

**US-5 Ask a visa question**
As a student, I want to ask about permits in my own words, so that I understand my options after graduation.
- Done when: every answer cites at least one official page, says "not legal advice", and says "I don't know" when the sources don't cover the question.

**US-6 Track applications**
As a student, I want to record where I applied and the status, so that nothing falls through the cracks.
- Done when: I can move a saved job through Saved, Applied, Interview, Offer, Rejected.

**US-7 Get reminders on my phone**
As a student, I want deadline and new-match reminders on my phone, so that I act in time.
- Done when: the mobile app receives a notification within a minute of a new match or a deadline 3 days away.

### Your turn (Phase 0 task for Abid)

Add two user stories of your own below, in the same format, from your own experience as an international student. Think about what you would really want from this app.

**US-8** _(Abid)_

**US-9** _(Abid)_

## How we measure success

| Measure | Target by week 26 |
| --- | --- |
| Visa answers that cite a correct official source (on our eval set) | 90% or more |
| Visa questions answered "I don't know" when sources don't cover them | 100% of the out-of-scope eval questions |
| Fit-score model beats a simple keyword-overlap baseline | Yes, on a held-out test set |
| Time from new job ad to user alert | Under 24 hours |
| Monthly cloud and API cost while in demo use | Under 25 euros |

## Risks

| Risk | What we do about it |
| --- | --- |
| Wrong visa information | Answer only from official sources, cite them, show "not legal advice", test with an eval set. |
| Job data source changes or disappears | The community-documented Bundesagentur jobsuche API is not official, so users can also paste job ads; no single source is required. |
| Personal data in CVs (GDPR) | Store CVs encrypted, let users delete everything, use made-up CVs for testing and demos. |
| Scope too large for 26 weeks | Map and cover-letter agent are stretch goals; cut stretch goals before the deploy or the showcase. |
| LLM cost | Cache answers, set a monthly budget alarm, use small models where they are good enough. |
