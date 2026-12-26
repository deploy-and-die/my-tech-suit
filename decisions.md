# Engineering Decisions

---

## Lead the portfolio with independent projects and production work

### Decision
Present Zaid as a software developer who builds products, experiments with independent ideas, and shares work through GitHub and Medium. Place a dedicated project collection before the production walkthroughs, with status labels based on the available project documentation.

The redesign uses an off-white editorial canvas, large typography, and visible borders. IRONWARDEN and Hulkbuster lead as full-width project features. After reviewing the transition into the engineering demos, extend the same palette to the walkthroughs, work, skills, and writing, using sage surfaces and a deep green footer.

### Alternatives Considered
- Keep the backend-first introduction and add project names to the footer.
- Pull project listings and activity from GitHub at runtime.

### Reasoning
A curated collection gives each project enough context to show the range of work. It also distinguishes prototypes, concepts, and work in progress from features running in production. The existing static site can serve it without a new dependency or API.

Both flagship projects benefit from showing what they are for and how far they have progressed. The redesigned identity feature separates the Rust prototype from the multi-tenant and AI roadmap. IRONWARDEN presents its scope as an open-source platform in development.

The original split between cream project cards and a navy demo made the transition look like a different site. Shared surface and accent colors preserve the demo's hierarchy and status cues while connecting it to the projects above.

### Decision Update
Keep the single-page layout and prioritize a short first pass. Show project summaries, selected results, and role summaries by default. Use native disclosures for flagship details, interactive walkthroughs, the engineering case study, and role bullets. Tighten spacing in the skills and writing sections while preserving their entry points.

### Alternatives Considered for the Shorter Layout
- Reduce spacing alone, which would still leave every demo and detail in the initial scroll.
- Move details to separate routes, which would add navigation and depart from the one-page portfolio.

### Trade-offs Accepted for the Shorter Layout
One action is needed to see detailed content. Keep the strongest evidence visible and preserve deep links to the interactive walkthroughs.

### Trade-offs Accepted
Project descriptions and statuses need manual updates as the projects evolve.

### Deliberately Cut
Live activity feeds, extra project pages, and claims of public releases without verified release evidence stay outside this iteration.

---

## Generate a separate résumé for Commenda

### Decision
Reuse the one-page résumé generator with a Commenda variant that emphasizes platform ownership, financial data correctness, workflow reliability, access control, and automation. Save it as a separate download.

Give consecutive bonus awards a standalone recognition bullet so the distinction is easy to scan and the wording stays within the confirmed facts.

### Alternatives Considered
- Replace the general résumé with an application-specific version.
- Rebuild the résumé in Word for this application.

### Reasoning
The separate PDF keeps the application focused while sharing the same layout, employment timeline, and contact details as the general résumé. The job description guides which experience to foreground.

### Trade-offs Accepted
The application version has its own summary and experience selections, so those should be reviewed if the underlying facts change.

### Deliberately Cut
Exclude unsupported claims about tax filings, tenant isolation, and production agent validation. Keep publishing and the public portfolio outside this task.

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

---

## Demonstrate backend workflows with replayable sample runs

### Decision
Add two client-side demos to the existing portfolio. Show the AI Accountant work as four functional stages alongside the Windows connector, and give Thunderbolt its own backup-decoding sample. Update the experience figure to 4.5 years and refresh the public résumé asset as part of the portfolio change.

### Alternatives Considered
- Keep the revamp illustration and describe the services only in the timeline.
- Connect the demo to a real upload endpoint or a deployed decoder.
- Automatically loop the animation while the page is open.

### Reasoning
An explicit run button gives readers control while showing extraction, processing, and output in a few seconds. Functional labels communicate service scope without guessing internal names. Sample counts are labeled separately from previously reported production outcomes, and the Thunderbolt card shows its current development status.

### Trade-offs Accepted
A scripted walkthrough illustrates the flow but cannot demonstrate live performance or decoder compatibility. With reduced motion enabled, the walkthrough can show its final output immediately.

### Deliberately Cut
Live file uploads, production integrations, and decoder hosting are outside the five-day scope. They would add data-handling and operational requirements without improving this portfolio walkthrough.

---

## Deploy the static export with Netlify CLI

### Decision
Use GitHub Actions v7 for checkout and Node setup, build with the lockfile and the existing static export configuration, then upload `out` with a version-pinned Netlify CLI.

### Alternatives Considered
- Guess a newer tag for the failing Netlify action wrapper.
- Migrate deployment to Netlify's Git integration.

### Reasoning
The CLI has its own release stream. Calling it directly avoids the unavailable wrapper and makes build failures distinct from upload failures. The workflow can reuse the configured Netlify site and credentials.

### Trade-offs Accepted
The workflow owns the CLI version and must update it periodically. A local build can validate the artifact, while a real workflow run is needed to validate credentials and publication.

### Deliberately Cut
A hosting migration and changes to other deployment workflows are outside this fix.

---

## Serve a short welcome greeting from the portfolio

### Decision
Bundle a short prerecorded greeting with the static site. Request playback on every page load or refresh. Keep the audio element hidden and retain one retry on a trusted interaction if autoplay is blocked.

Restore the existing female Samantha recording. Sound produced a new take, but its files could not be transferred into the workspace.

### Alternatives Considered
- Generate speech in each visitor's browser.
- Wait for a click before attempting any playback.
- Keep the visible player as a manual fallback.

### Reasoning
A bundled clip gives visitors the same delivery across devices and keeps the greeting independent of a runtime speech service. The first version exposed native controls, but the portfolio owner wants the greeting to be heard without a player or caption in the hero.

### Trade-offs Accepted
Audible autoplay may be blocked by browser settings. The fallback can start the clip when a visitor is interacting with another part of the page. Removing the player also removes manual replay and pause from the portfolio.

### Deliberately Cut
Custom playback controls, background music, and repeated retries after the first interaction are outside the scope of this greeting.
