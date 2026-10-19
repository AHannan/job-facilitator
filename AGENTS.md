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

INFINNI CURRENT Oct19 BLOCKED: Chrome frame-discovery and Runtime.enable timeouts; no data disclosed/uploaded/submitted. Same owner/key/claim below remains reserved. roles/infinni.html and output/pdf/abdul-hannan-infinni.pdf ready;2A4/selectable, both pages reviewed; native print/toolbar unverified. See applications/2026-10-19-infinni.md. Restore browser then inspect form and obtain recipient-specific disclosure consent. Visa sponsorship unconfirmed. Tab1350339953 may auto-close; no form state. No count change.

ACTIVE PICK Oct19 Zopa Senior Java/Kotlin Software Engineer London. Owner `codex-zopa-20261019-j91f`; key `zopa|8ee00aac-59e0-49a4-afc5-2e8a33a0f665`; claim `applications/claims/b9abc2c6bc59013d017ccd9e60ab87d2598cf1c699f04aaeea41bc64f8a11974.json`. Owns applications/2026-10-19-zopa.md, roles/zopa.html/PDF. Official live JD checked; preparing, no disclosure/submission. London preference and sponsorship to resolve; do not duplicate.

ACTIVE PICK Oct19 ING Senior Java Engineer Madrid REQ-10121137. Owner `codex-ing-20261019-j91b`; key `ing|req-10121137`; claim `applications/claims/b8aee3437590da90c2f945cfe7c25aec6c0d88d2dfe09221eff9a93f258278b4.json`. Owns applications/2026-10-19-ing.md, roles/ing.html/PDF if created. Official JD reviewed; visa support unconfirmed, checking application. No data disclosed/submitted. Do not duplicate.

ACTIVE PICK Oct19 INFINNI Senior Backend Software Engineer Java Tenerife4964370101. Owner `codex-infinni-20261019-j91b`; key `infinni|4964370101`; claim `applications/claims/487dcc285236beae9decc5fb14ad623edd4fa47a12147c786c4ec9d288a95979.json`. Owns applications/2026-10-19-infinni.md and roles/infinni.html/PDF if created. Official vacancy live with relocation package; visa sponsorship unconfirmed. No disclosure/submission. Counts35,target32/52 unchanged. Do not duplicate.

ACTIVE PICK Oct19 Mollie Senior Application Engineer Lisbon. Owner `codex-mollie-20261019-h78e`; key `mollie|32a7c7bb-00c6-4a15-b114-65ad1025fbc7`; claim `applications/claims/e646ef791f92a1d4f8cc5a2ac4b49d68249005c6d042e3634f9117ca343b0f45.json`. Owns applications/2026-10-19-mollie.md and roles/mollie.html/PDF if created. Checking official vacancy/visa eligibility; no disclosure/submission. Counts35,target32/52 unchanged. Do not duplicate.

SumUp current Oct19 BLOCKED: Localization8773687002 Chrome explicitly denies originating IP/country PK. No bypass/CV/data/submission; tab closed. Proof output/applications/sumup-localization-country-blocked.png; reserved claim persists. Asked user whether broaden search beyond newsletter to Java/Spring roles vs remaining stretches. Counts34,target31/52 unchanged. Details applications/2026-10-19-sumup.md. No active file owner.

ACTIVE PICK Oct19 SumUp newsletter#17 Senior Fullstack Localization Berlin8773687002. Owner `codex-sumup-20261019-f56c`, key `sumup|8773687002`. Official JD live; preparing review/application, no disclosure yet. Owns roles/sumup.html if created and applications/2026-10-19-sumup.md. Go/TMS gaps, do not invent. Separate prior fiscalization role was country/IP blocked; no bypass. Other chats do not duplicate.

Wolt completed Oct19: Engineering Manager Chat Platform8256322/display3538971 submitted with approved data/privacy acknowledgement, Helsinki visa-relocation option and demographic declines. Explicit thank-you/received receipt verified; proof output/applications/wolt-submitted.png. Honest technical-lead PDF2A4/selectable, both pages reviewed. Native print/toolbar checks unverified. Completed tab closed; no verification pending. Total34,target31/52,21 remaining. Claim submitted, no active file owner. Do not duplicate. See applications/2026-10-19-wolt.md.

Qonto completed Oct19: Senior/Staff Go Backend a2a71652-40f6-4c1a-8ae1-90127e0ce1cf submitted, Lever thanks receipt verified. Java professional experience; Python maintenance/support only; no professional Go/Ruby, learning approved. Berlin hybrid relocation/visa required. PDF2A4/selectable, both pages reviewed; future-job contact unchecked. Proof output/applications/qonto-submitted.png. Total33,target30/52,22 remaining. Completed tab closed, no verification pending. Atomic claim submitted; no active owner. Do not duplicate. See applications/2026-10-19-qonto.md.

Callsign FINAL Oct19: existing tab changed to /apply/?success; explicit Your application has been submitted successfully receipt inspected/saved output/applications/callsign-submitted.png. No second submit by this chat; user actions between turns unknown. Counted now: total32,target29/52,23 remaining. Tab closed, no verification pending, do not duplicate. Prior stalled-state entries below superseded.

Callsign latest Oct19: user approved all listed data/submission and UK right No. Form complete, PDF upload verified, expected AED30000/month negotiable/current withheld, two-month notice explained in cover letter because dropdown omits2months. Submit clicked ONCE; stuck Submitting, console Cloudflare Turnstile300030/reset errors, NO receipt. Counts31/target28of52 unchanged. USER TAKEOVER pending in preserved tab1350339879; do not retry/duplicate without inspecting outcome. Proof output/applications/callsign-submission-stalled.png. Same reserved claim awaiting-user; see applications/2026-10-19-callsign.md.

Callsign updated Oct19: UAE/full-stack approved; salary delegated, chosen AED30000/month negotiable/current withheld. Tailored HTML/PDF ready, PDF2A4/selectable and both pages reviewed. Await specific Callsign/Workable data-sharing approval plus UK work-authorization No confirmation (required on UAE form). No data entered/uploaded; tab1350339879 preserved. Same reserved claim/owner. See application log; totals31/28of52 unchanged.

Callsign current handoff Oct19: awaiting UAE/full-stack preference and expected AED/month salary. Official BD71CEB924 live, form inspected, no upload/submission. Current salary withheld; form asks UK authorization despite UAE location. Tab1350339879 preserved. Existing title-key claim stays reserved; do not claim again by requisition. Log applications/2026-10-19-callsign.md. Counts31/target28of52 unchanged.

ACTIVE PICK Oct19 Callsign #20 Software Engineer Full Stack Abu Dhabi. Owner `codex-callsign-20261019-b21f`, key `callsign|software-engineer-full-stack|abu-dhabi`, claim `applications/claims/a3ffb2520531d3fd3f2086b1c701c2dc6883e05e4acfa5080ed1ec0ebb2e6c6b.json`. Official-role review underway; UAE/full-stack preference pending. Owns applications/2026-10-19-callsign.md and roles/callsign.html if created. Do not duplicate. Shared records reread before minimal edits.

Bending Spoons completed Oct19: Software Engineer69c3ec6cf2164aed6ede175b submitted after approved Gmail verification; explicit Application submitted receipt verified. Madrid Spain, visa sponsorship required/case by case; PDF2A4/selectable and both pages reviewed. Both GPAs3.8/4 user-confirmed. Optional predictive-algorithm training consent unchecked. Proof output/applications/bending-spoons-submitted.png. Total31, target28/52,24 remaining. Completed application/Gmail tabs closed; no verification pending. Atomic claim submitted; do not duplicate. No active file owner. See applications/2026-10-19-bending-spoons.md.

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
`nACTIVE PICK Oct19: Celonis Java Metadata Platform DB7997059003 Munich. Owner codex-celonis-20261019-g67d; key celonis|7997059003; claim applications/claims/e27a2fa3d38adcfe1d5bcd6a7fbcaae9227f27d3ef4317d93a1ce554d08a1fe2.json. Owns applications/2026-10-19-celonis.md and roles/celonis.html/PDF. Live form verified, sponsorship/relocation funding unconfirmed, preparing CV. No personal data entered/submitted. Do not duplicate. Source applications/2026-10-19-java-expanded-opportunities.md. Counts34,target31/52 unchanged.
`nCelonis CURRENT Oct19: awaiting recipient-specific disclosure/submission approval. Tailored roles/celonis.html and output/pdf/abdul-hannan-celonis.pdf ready;2A4 selectable, both pages visually reviewed. Native print-preview/toolbar unverified. Form tab1350339922 marked handoff. Required salary free-text: Negotiable proposed, current salary withheld; work right No, sponsorship Yes, Munich relocation Yes. Privacy and truthfulness acknowledgement plus AI resume matching disclosed. Claim awaiting-user, same owner/key. Source applications/2026-10-19-java-expanded-opportunities.md. No data entered/uploaded/submitted; counts34,target31/52 unchanged.
`nCelonis CURRENT Oct19: user approved recipient-specific disclosure/submission, form complete and PDF uploaded. Initial processing error resolved by reload/rebuild; next submit now awaits emailed8-character human-verification. Fresh Gmail-code/verification approval requested. Tab1350339922 marked handoff; receipt/state verified, screenshot removed. Claim awaiting-user remains reserved, same owner/key. No success receipt; counts34,target31/52 unchanged. Other output/tmp screenshot deletions found on entry are unrelated WIP, left untouched.


Celonis FINAL Oct19: submitted after user-approved Gmail code retrieval and human-verification. Official /7997059003/confirmation says Thank you for applying / Your application has been received. receipt/state verified, screenshot removed. PDF attached, Negotiable salary, two-month notice subject to visa, work authorization No, sponsorship/relocation Yes. Optional demographic questions/consent untouched. Total35,target32/52,20 remaining. Application/Gmail tabs closed; no verification pending. Claim submitted; do not duplicate. No active file owner.

## PICKED Oct19 — Zartis Senior Software Engineer (Backend Focused)
Key `zartis|a2448888-0db9-4bfd-b596-5d47ed303fa1`; owner `codex-zartis-20261019-j91f`; claim `applications/claims/9f8dad80893d622e56fc3301d3bee4b0b67df6daf2d9d2ee2d1400fc7f0befc1.json`. Owns applications/2026-10-19-zartis.md and roles/zartis.html/PDF if created. Official https://jobs.lever.co/zartis/a2448888-0db9-4bfd-b596-5d47ed303fa1 inspected: Java/Spring Boot, PostgreSQL/MongoDB,7+ years. European Timezone/hybrid metadata and100% remote benefit; Pakistan eligibility/relocation unconfirmed. Reviewing application before tailoring or disclosure. Do not duplicate. Counts35,target32/52 unchanged.


Mollie CURRENT Oct19: AWAITING USER. Tailored roles/mollie.html and output/pdf/abdul-hannan-mollie.pdf ready; exactly2A4 selectable, both pages visually reviewed. Native print/toolbar unverified. Await Mollie/Ashby-specific CV/contact/location/sponsorship disclosure approval and yearly gross salary (Negotiable proposed). No data entered/uploaded/submitted. Tab1350339946 handoff. Owner codex-mollie-20261019-h78e, key mollie|32a7c7bb-00c6-4a15-b114-65ad1025fbc7; reservation persists. Details applications/2026-10-19-mollie.md. Counts35,target32/52 unchanged.

Zartis CURRENT Oct19 — BLOCKED, reservation persists. Official JD and application read through web lookup: Java/Spring Boot, PostgreSQL/MongoDB,7+ years; remote benefit but European Timezone/hybrid metadata. No evidence of Pakistan employment eligibility or sponsored relocation. In-app application tab creation attempted; accessibility returned previous-page error then CDP focus timeout. No personal data entered, files uploaded, or submission attempted. Browser must be usable before application can continue; eligibility must be clarified without inventing work rights. No CV produced or PDF checks performed. Gaps to prep: DDD, Airflow/BigQuery, Python data processing and e-commerce experience where not supported by master; do not claim them. Optional future-job contact should remain unchecked. Official form requests CV, name, email, phone and LinkedIn; AI-assisted review notice present. Source https://jobs.lever.co/zartis/a2448888-0db9-4bfd-b596-5d47ed303fa1/apply . Counts unchanged by this chat. No messages sent. Resume with same claim/key, never duplicate.

Image sweep: the five resolved Celonis images seen on entry were subsequently removed by concurrent work, with cleanup and receipt text recorded in the Celonis log. This chat removed no images. Final sweep found mollie-1.png and mollie-2.png in tmp/pdfs; kept because Mollie belongs to another still-open claim. Final PDFs untouched. Other chats' concurrent files preserved.


Zopa CURRENT Oct19 AWAITING USER: owner `codex-zopa-20261019-j91f`, key `zopa|8ee00aac-59e0-49a4-afc5-2e8a33a0f665`, claim `applications/claims/b9abc2c6bc59013d017ccd9e60ab87d2598cf1c699f04aaeea41bc64f8a11974.json`. CV `roles/zopa.html`, `output/pdf/abdul-hannan-zopa.pdf` prepared; two A4 pages/selectable text, both pages visually reviewed. Native print-preview/toolbar unverified. Official Lever form tab1 preserved. No data entered/uploaded/submitted. Await London hybrid/Kotlin-learning preference, salary answer (Negotiable proposed), and permission to share CV/contact details, Karachi location, current employer, LinkedIn/portfolio, sponsorship required/currently no UK visa, two-month notice subject to visa with Zopa via Lever under applicant privacy notice. Optional demographics/pronouns/adjustments remain blank. Counts unchanged. Reservation persists; do not duplicate.
