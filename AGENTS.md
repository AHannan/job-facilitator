# Repository Guidelines

## Shared Purpose & Sources of Truth

This file coordinates Codex and Claude working in the same repository. Both agents should read `AGENTS.md` and `CLAUDE.md` before editing. Keep shared coordination rules here and detailed CV tailoring instructions in `CLAUDE.md`; avoid duplicating them. If instructions conflict, follow the user's current direction and flag unresolved conflicts before dependent edits.

`index.html` is the factual master CV. `roles/<company>.html` holds independent tailored copies, `home.html` lists them, and `COMPANIES.md` tracks applications. Pages use inline CSS and JavaScript, with an embedded headshot.

## Coordination & Ownership

Before starting, inspect `git status --short` and relevant diffs. Treat existing edits as work in progress; never discard, overwrite, or reformat them incidentally.

For concurrent work, agree on file ownership through the user's conversation or a handoff note below. Only one agent should edit a given file at a time. Coordinate changes to shared files (`index.html`, `home.html`, and `COMPANIES.md`) explicitly. Neither agent can assume it sees the other's conversation or receives messages automatically.

Before resuming a handoff, reread the current files and diffs. Do not repeat completed work or commit another agent's unrelated changes. If edits overlap unexpectedly, preserve them and resolve ownership before continuing.

## CV Workflow & Safety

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

Update this section when transferring unfinished work; clear stale entries after completion.

- **Owner / task:** None active.
- **Files owned:** None.
- **Completed / decisions:** AI application batch completed 2026-10-16: ImagineArt, ElevenLabs and Agoda submitted with user authorization; all three site receipts confirmed. See `applications/2026-10-16-ai-saas.md`. Master and submitted copies corrected to Python maintenance/support only. Current salary withheld. Earlier role copies require Python wording correction before reuse.
- **Verification:** Corrected PDFs each have two A4 pages and selectable text; all six rendered pages visually reviewed. Submission receipt screenshots saved in `output/applications/`. Native print preview/navigation/body-class interactions remain unverified; styles/scripts unchanged.
- **Next steps / blockers:** Java batch completed 2026-10-17: Adyen and Picnic site receipts confirmed; Eva LinkedIn invitation sent and application email sent from ahannanhere@gmail.com to eheijblom@spilberg.nl with manually attached Spilberg PDF. Gmail Sent verified; proof in `output/applications/spilberg-email-sent.jpg`. See `applications/2026-10-16-java-backend.md`. Do not resend. Java backend primary, AI optional. No interviews booked.

LinkedIn saved-item review completed 2026-10-17: see `LINKEDIN-SAVED.md`. All11 posts/articles and1 saved job archived before unsaving; both LinkedIn views empty. Applied40/InProgress5 unchanged. WAES and Swisscom highest new priorities; act digital/99x require Portugal eligibility check. No applications/messages sent during review.


Java follow-on 2026-10-17: see `applications/2026-10-17-java-follow-on.md`. WAES submitted via manual form with text CV, no PDF; receipt verified. Do not resubmit. Swisscom submitted by user 2026-10-17; explicit user confirmation recorded, no independent receipt inspection. Do not resubmit. Manny invitation pending. act digital /99x eligibility inquiries sent and verified; await replies before full applications. Wheely skipped on explicit Java-only direction; Flow Traders saved requisition unavailable. Eight cumulative applications (seven independently verified, Swisscom user-confirmed), no interviews. `jobs.html` is the maintained HTML tracker. No active file owner between turns.


Germany batch 2026-10-17: user requested all4 Germany roles and weekend target50. Three CVs prepared/registered: scalable-capital (both distinct requisitions), zalando (no-photo anon tight), fut-ure. All3 PDFs have2 A4 selectable pages; all6 renders reviewed. See `applications/2026-10-17-germany-application-drafts.md`. No new submissions in batch. Chrome extension disconnected, absent from browser inventory; do not keep retrying. Pending user replies: specific data/destination approval for all4, and choice of reconnecting Chrome or using in-app browser. Do not transmit before consent. Weekend counter5/50 (Saturday submissions only), cumulative8. Tracker statuses Prepared; do not count drafts. No active file owner between turns.
