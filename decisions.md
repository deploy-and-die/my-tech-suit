# Engineering Decisions

---

## Prioritize current product ownership in the résumé

### Decision
Keep the single-column, one-page PDF. Lead the Karbon Business experience with ownership of the AI Accountant workflow, connected services, and connector app. Record prepaid card as a separate responsibility under the same employer and put the Tally backup decoder in a personal projects section.

Give the October and November 2026 bonuses a dedicated recognition bullet. Use the confirmed project name, Thunderbolt, and report 60-65% completion as a development estimate.

Describe the usual delivery cadence as one or two feature releases every two weeks, replacing the earlier one-time release count. Give workflow orchestration, messaging, caching, and database optimization a dedicated experience bullet. Put planned AI reconciliation work at the end of the role, explicitly labeled as an upcoming contribution.

### Alternatives Considered
- Keep a separate Career Highlights block above Experience.
- Split AI Accountant and prepaid card into separate role entries.
- Add a second page for recent releases, recognition, and the personal project.
- List the workflow tools only under Technical Skills or defer mentioning reconciliation until work begins.

### Reasoning
The current role has enough concrete evidence to lead on its own, including service scope, release cadence, reliability outcomes, and mentorship. Removing the repeated highlights frees room for recent work and the personal project. One employer entry keeps the employment timeline clear and distinguishes broader responsibility from a formal title change.

Naming how Temporal, Amazon SQS, and Redis were used shows the breadth of the production work. The regular cadence gives readers a better sense of typical delivery than a single two-week period. An explicit upcoming label distinguishes the requested reconciliation contribution from past results and from ownership of that initiative.

### Trade-offs Accepted
The highest-impact bullets now carry the weight of the former highlights block. The first draft described Thunderbolt as in development because the estimate had no defined milestone baseline. The revised entry reports the requested estimate explicitly, with the understanding that it will need updating as the project progresses.

### Deliberately Cut
Omit unnamed release details and results for planned reconciliation work. The regular release cadence already conveys the delivery pace. A longer project case study falls outside the five-day scope.

## Share the revised PDF before publishing it

### Decision
Generate the review PDF under `output/pdf/` from the existing ReportLab source. Keep the public download at its current revision until the user reviews the update.

### Alternatives Considered
- Replace the public PDF during generation.
- Share proposed résumé copy in chat before generating a PDF.

### Reasoning
The generated PDF lets the user review the actual reading order and layout while keeping the current portfolio download stable. The existing generator keeps future edits reproducible.

### Trade-offs Accepted
The review PDF and the public download temporarily differ. Publishing requires a separate sync after review.

### Deliberately Cut
Exclude portfolio edits and deployment from this review step. The requested deliverable is the résumé for first review.
