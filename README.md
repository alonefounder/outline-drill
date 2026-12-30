# OutlineDrill

A timed answer-outline trainer for exam answer writing (UPSC-style mains and any paper with word limits).

## The problem, and how we know it is real
A UPSC GS paper gives roughly three hours for twenty questions, so a candidate has about nine minutes per question while the paper itself caps answers at 150 words. The consistent failure mode reported by aspirants and coaches is truncated answers: the point is known, the clock and the word cap are not respected, so the last body point and the conclusion never land. OutlineDrill trains exactly that constraint: a countdown plus a live word budget, a skeletal six-beat structure, an automatic truncation verdict when time locks, and a tagged error log per attempt.

## What it does
- Question bank (mains-style) or custom question
- Configurable minutes (default 7) and word budget (default 150)
- Six-beat outline template with per-beat word counts
- Live total counter with budget bar; over-budget turns red
- Hard lock at time-up with a truncation verdict
- Post-drill error log with eight failure tags
- Attempt history in IndexedDB, CSV and JSON export
- Self-checks panel proving each feature works on the live page

## Track
Everyday Life and Learning.

## Business brief (summary)
Who: competitive-exam candidates (over a million sit the UPSC CSE cycle yearly, plus state PSC and other written exams) who can answer in their head but lose marks to the clock. Today they practise full answers slowly or not at all. OutlineDrill makes the constrained skill trainable in 7-minute reps. Money: free core, paid tier with PYQ-tagged question banks and progress analytics, coaching-institute licences. Next three months: 500-question PYQ-tagged bank, two coaching pilots, mobile layout.

## Data care
Everything is local: attempts live in IndexedDB in the browser. No account, no server, no tracking.

## Try it
Live app: https://alonefounder.github.io/outline-drill/

Built for VentureForge: Winter Break Startup Challenge (Devpost 32470), solo entry. Stack: plain HTML/CSS/JS, IndexedDB.

**Demo video** - https://vimeo.com/1258693940 (1:04 walkthrough: setup, drill, outline editor, budget bar, verdict, save)
