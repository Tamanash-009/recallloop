# RecallLoop

**A private retrieval-practice notebook for students and self-directed learners.**

RecallLoop lets you create questions and concise answers, practise them without looking, and schedule another review based on how recall felt. It preserves the exact card version used in a review so later edits don't rewrite history. No account, backend, AI service, or subscription is needed.

**[Open the live demo](https://recallloop-ten.vercel.app/)** · Personal portfolio project · No sign-in required

## Product preview

![Actual RecallLoop Today dashboard](docs/today.png)

![Actual Reveal and review workflow](docs/review.png)

<img src="docs/mobile.png" width="390" alt="RecallLoop mobile dashboard" />

Screenshots use fictional example data.

## Who it helps and why

| Audience | Practical benefit |
| --- | --- |
| Students preparing for exams | Set up short topic-specific practice sessions and review due questions. |
| Developers revisiting concepts | Store concise explanations and practise recall of technical topics. |
| Self-directed learners | Keep a private backup and track the exact answer used for previous reviews. |

## Try the review cycle

1. Open the [live app](https://recallloop-ten.vercel.app/) and create a card or load the demo.
2. Open a due question, try answering first, then reveal and choose Again, Good or Easy.
3. Inspect review history, edit a card and export a backup; the prior reviewed version stays intact.

## What makes it useful

- Write, edit, archive and restore topic-organized cards.
- Review cards only when due, reveal the answer explicitly and choose Again, Good or Easy.
- Retain the original question and answer in each review snapshot, even if the source card is edited later.
- Export or restore a versioned JSON backup, validate imports before changing the notebook.
- Use a small, installable PWA that stores data locally. The offline app shell is cached after the first successful online visit.

## Run locally

Node.js 20+ and Python 3 are sufficient. No production npm dependencies are required.

```sh
npm test
npm run build
npm start
```

Visit http://localhost:8093. For deployment, use the static output directory `dist`. The included Vercel configuration builds from source and serves that directory with security headers.

## Review logic

Again schedules the next card review 10 minutes later. Good doubles the prior interval with a minimum of one day; Easy triples it with a minimum of three days. Both are capped at 365 days. Editing creates a new card version and resets its due date. The scheduler is a simple transparent heuristic, not a validated learning intervention or guarantee of recall outcomes.

## Architecture

```mermaid
flowchart LR
  A[Responsive UI] --> B[App state and review session]
  B --> C[Scheduling and validation model]
  C --> B
  B --> D[Same-origin localStorage]
  D --> B
  B --> E[JSON backup and validated restore]
  F[Service worker] --> G[Static shell for offline use]
```

The app sends no notebook content to external endpoints. A backup contains private content; store and share it carefully. There is no cloud sync, encryption at rest, data recovery service, or cross-device synchronization. The app detects changes in another tab before saving, but browser storage is not a transactional multi-user database. Browser clearing may remove content; export regular backups.

## Quality

- 20 model tests including due date calculation, archive/restore, invalid backups, snapshot preservation and stale version rejection.
- 23 real Chromium assertions pass, including checks against the deployed-style security headers. Browser test script in `tests/browser.py` exercises actual review, editing, backups, hostile text, local offline use, multiple viewport sizes and persistence. Requires Python Playwright with Chromium installed. Run after building and starting the local test server (`python tests/serve.py 8093`). The CHROMIUM_PATH environment variable selects the executable.
- No paid services or API keys.
- Keyboard controls, native dialog, semantic landmarks, reduced motion, responsive layout.

## Deployment

The public static deployment uses the reviewed source and the documented build command. Physical-device install, Firefox and Safari remain separate verification steps.

## Versioned review history

![Actual history view showing the preserved review snapshot](docs/history.png)

