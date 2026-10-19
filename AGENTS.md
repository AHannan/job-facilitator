# Repository Guidelines

## Shared Purpose & Sources of Truth

This file coordinates Codex and Claude working in the same repository. Both agents should read `AGENTS.md` and `CLAUDE.md` before editing. Keep shared coordination rules here and detailed CV tailoring instructions in `CLAUDE.md`; avoid duplicating them. If instructions conflict, follow the user's current direction and flag unresolved conflicts before dependent edits.

`index.html` is the factual master CV. `roles/<company>.html` holds independent tailored copies, `home.html` lists them, and `COMPANIES.md` tracks applications. Pages use inline CSS and JavaScript, with an embedded headshot.

## Coordination & Ownership

Before starting, inspect `git status --short` and relevant diffs. Treat existing edits as work in progress; never discard, overwrite, or reformat them incidentally.

For concurrent work, agree on file ownership through the user's conversation or a handoff note below. Only one agent should edit a given file at a time. Coordinate changes to shared files (`index.html`, `home.html`, and `COMPANIES.md`) explicitly. Neither agent can assume it sees the other's conversation or receives messages automatically.

Before resuming a handoff, reread the current files and diffs. Do not repeat completed work or commit another agent's unrelated changes. If edits overlap unexpectedly, preserve them and resolve ownership before continuing.

## CV Workflow & Safety

Before picking a job, check `applications/claims/*.json` (when present), the source list's PICKED notes, and this handoff. Use the `pick-job-and-apply` skill's atomic claim helper when available, then mark the source list PICKED before application work. All chats must honor these reservations, including blocked/awaiting-user claims; never take over based on age or a chat ending. Legacy prose claims remain binding. Separate clones/cloud workspaces do not share local claims and must coordinate before applying.

Check the ledger before creating `roles/<company>.html`; reuse existing company entries. Follow the six tailoring levers in `CLAUDE.md`, preserve facts and metrics, and report unsupported qualifications as **Gaps to prep**. Register new versions in both the hub and ledger. Correct facts in the master first.

Never read or search `DO-NOT-READ/`. Never copy private scratch data from `info.txt` into pages or commits.

## Development & Verification

There is no build, dependency installation, automated test suite, or lint command.

```powershell
Start-Process ./home.html
Copy-Item index.html roles/example-company.html
Start-Process ./roles/example-company.html
```

Match existing two-space indentation and lowercase kebab-case filenames. Preserve print CSS, toolbar behavior, and embedded images. Verify navigation, body-class toggles, and exactly two A4 pages through browser print preview with background graphics enabled. Record checks actually performed; identify any remaining verification.

## Handoff Record

ACTIVE PICK 2026-10-19: Bending Spoons — Software Engineer (newsletter #6), owned by Codex application chat. Do not pick/apply in another chat. Preparing application; not submitted. Owns roles/bending-spoons.html (when created), applications/2026-10-19-bending-spoons.md and newsletter claim. Shared hub/ledger/tracker edits will be minimal and reread first. N26 #1 unavailable: official vacancy404 and live board has zero Backend results; not submitted. Other jobs remain available.

Newsletter review 2026-10-19: all 26 opportunities and fit assessments saved in `applications/2026-10-19-newsletter-opportunities.md` at user request for cross-chat takeover. Recommended N26 first; Callsign conditional on UAE/full-stack interest; Bending Spoons next; Wolt management stretch, Qonto conditional Go switch. Visa claims unverified; most exact JDs not inspected. Research backlog only, no applications/messages/approvals or count changes (latest cumulative30, target27/52). Check the note before continuing. No active owner.

Update this section when transferring unfinished work; clear stale entries after completion.

- **Owner / task:** None active.
- **Files owned:** None.
- **Completed / decisions:** AI application batch completed 2026-10-16: ImagineArt, ElevenLabs and Agoda submitted with user authorization; all three site receipts confirmed. See `applications/2026-10-16-ai-saas.md`. Master and submitted copies corrected to Python maintenance/support only. Current salary withheld. Earlier role copies require Python wording correction before reuse.
- **Verification:** Corrected PDFs each have two A4 pages and selectable text; all six rendered pages visually reviewed. Submission receipt screenshots saved in `output/applications/`. Native print preview/navigation/body-class interactions remain unverified; styles/scripts unchanged.
- **Next steps / blockers:** Java batch completed 2026-10-17: Adyen and Picnic site receipts confirmed; Eva LinkedIn invitation sent and application email sent from ahannanhere@gmail.com to eheijblom@spilberg.nl with manually attached Spilberg PDF. Gmail Sent verified; proof in `output/applications/spilberg-email-sent.jpg`. See `applications/2026-10-16-java-backend.md`. Do not resend. Java backend primary, AI optional. No interviews booked.

LinkedIn saved-item review completed 2026-10-17: see `LINKEDIN-SAVED.md`. All11 posts/articles and1 saved job archived before unsaving; both LinkedIn views empty. Applied40/InProgress5 unchanged. WAES and Swisscom highest new priorities; act digital/99x require Portugal eligibility check. No applications/messages sent during review.


Java follow-on 2026-10-17: see `applications/2026-10-17-java-follow-on.md`. WAES submitted via manual form with text CV, no PDF; receipt verified. Do not resubmit. Swisscom submitted by user 2026-10-17; explicit user confirmation recorded, no independent receipt inspection. Do not resubmit. Manny invitation pending. act digital /99x eligibility inquiries sent and verified; await replies before full applications. Wheely skipped on explicit Java-only direction; Flow Traders saved requisition unavailable. Eight cumulative applications (seven independently verified, Swisscom user-confirmed), no interviews. `jobs.html` is the maintained HTML tracker. No active file owner between turns.


Germany batch 2026-10-17: user approved all4 and selected in-app browser. Zalando ZEOS submitted; thank-you receipt and screenshot verified. Do not resubmit. Scalable Client and Clearing submitted; both success receipts verified. Do not resubmit. User confirmed no criminal record/pending charges and plans to continue HanCraft (outside employment Yes). User approved certificate dates and sharing three certificates; corrected master and Scalable/FUT-URE copies, regenerated two-page PDFs, uploaded certificates to both Scalable forms. Submitted Zalando copy preserved; correct older copies before reuse. FUT-URE email approved, awaits CV Gmail login in in-app browser. See `applications/2026-10-17-germany-application-drafts.md`. Current weekend8/50, cumulative11. In-app tabs25/27 success receipts,29 Gmail password step,26 Zalando receipt. No active file owner between turns.


EU Java batch 2026-10-18: 12 additional confirmed submissions this turn: JetBrains Licensing and Web Development; FUT-URE email; Wypoon open application; GetYourGuide User Platform and Senior Backend; Raisin B2B; Personio Payroll; Scalable Banking, Trading and Broker; EPAM Senior Java. Weekend20/52, cumulative23 (three Friday excluded). See `applications/2026-10-18-eu-blue-card.md` and `jobs.html`. Eight tailored CV PDFs verified two A4 pages/selectable text; all16 pages visually reviewed. Receipts saved in `output/applications/`. Native print-preview and toolbar interaction checks remain unverified. AppGlass CV/form prepared, new emailed human-verification approval needed; Chrome4 tab1350339692 preserved. Gecko DNS failure persists. Dynatrace skipped by user. New employer leads Solaris/Kadmos require specific recipient/data consent and visa eligibility checks. No interviews booked; no active file owner between turns. Do not duplicate confirmed applications; current salary withheld.


Resume follow-on Oct18: AppGlass and Zalando Bucharest Java/Kafka2725126 now submitted, receipts verified and tabs closed. Weekend22/52 cumulative25. Solaris/Kadmos CVs and current Zalando CV generated from corrected master,2A4 selectable, all6 pages reviewed, no-photo applied. Older submitted Zalando ZEOS PDF archived. Hourly CLOUD task6ad50db05eb0819093d10cbc03222ae8 active in Asia/Karachi, end dateOct19; prompt says stop application work13:00PKT Oct19. Cloud may lack local file/browser access and must fall back to official-role research, skip blockers and report honestly. See latest application log. No AppGlass verification pending. No active file owner between turns.


Oct19 application run: Gecko job5171 submitted after DNS recovered, receipt verified/closed. Target23/52 cumulative26. Solaris/Kadmos recipients and data approved plus Solaris employee-connections No. Both CVs uploaded/forms complete, now pending fresh emailed human-verification approval (batched question sent). Tabs Chrome4 Solaris1350339745, Kadmos1350339748 marked handoff. See applications/2026-10-19-java-applications.md for current state. Amadeus R35377 account/password gate skipped; SumUp Berlin fiscalization blocked by country/IP, no bypass. No new CV generated this run. No active file owner between turns.

Schedule correction Oct19: original date-only expiry completed too early. Replacement task6ad57d2663548190b235cfc30bb8ded3 Active, custom hourly on-hour RRULE UNTIL20261019T080000Z (13:00PKT today), next08:00PKT. Prompt synchronized23/52. See Oct19 log. Pending Solaris/Kadmos fresh verification approval remains required. No other browser tabs need preserving.


Solaris/Kadmos verification completion Oct19: user approved both fresh human-verification steps. Initial stale codes rejected, forms rebuilt/new codes accepted. Both /confirmation receipts verified and screenshots saved (solaris-submitted.jpg, kadmos-submitted.jpg); tabs and Gmail closed. No verification pending. Target25/52 cumulative28,27 remaining. Tracker, hub and ledger updated. No active file owner.


IDnow completion Oct19: Java4822285101 submitted after approved emailed human-verification; /confirmation receipt verified. Manual CV text, EUR95000 gross annual, visa/work authorization required. Proof output/applications/idnow-submitted.jpg. Total29; target26/52,26 remaining. Application and Gmail tabs closed; no verification pending. Do not duplicate. See Oct19 log. No active file owner.


Flix completion Oct19: Orion8545023002 submitted with approved PDF/data/privacy acknowledgement, Kotlin learning willingness and on-call Yes. No professional Kotlin experience claimed. /job-success receipt verified; proof output/applications/flix-submitted.jpg. Total30, target27/52,25 remaining. Completed tab closed; no verification pending. Do not duplicate. See Oct19 log. No active file owner.
