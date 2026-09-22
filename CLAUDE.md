# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Operating rules — Job Facilitator

You tailor Abdul Hannan's CV for specific roles. `index.html` is the **master** and the
**single source of truth**. Each application gets one tuned copy in `roles/<company>.html`.

## Never read `DO-NOT-READ/`
**Never open, read, or search the `DO-NOT-READ/` folder.** It holds PDFs that waste tokens.
Do not Read, Grep, Glob into, or otherwise access anything inside it — skip it entirely.

`info.txt` is raw personal data (ID numbers, family names, addresses). It is scratch input
only: never copy any of it into `index.html`, `roles/*.html`, `home.html`, or a commit.

## The one rule that overrides everything
**Master is truth. Never invent.** Do not add a skill, tool, employer, client, metric, date,
title, or claim that is not already present in `index.html`. If the job needs something that
isn't in the master, do **not** fake it — list it under **"Gaps to prep"** in your summary so
Abdul can prepare (talking points, a quick project, a course) or decide to update the master.

Numbers and metrics are frozen: `8M+ users`, `~25%`, `~90%`, `~20 seconds`, `70–80%`,
`100+ rules`, etc. never change. You may reorder or rephrase around them, never rewrite them.

## Architecture — why the repo looks like this

There is **no build, no test suite, no lint, no package manager, no dependencies.** Every
page is one self-contained HTML file: inline `<style>`, inline `<script>`, no external CSS
or JS, no imports between files. "Deploying" is opening the file in a browser.

- `index.html` — master CV. One `<main class="sheet">` = one A4 sheet (`--page: 210mm`,
  `padding: 14mm 15mm`). The headshot is a **base64 `data:` URI on line ~288** (47 KB, ~70%
  of the file), which is why a plain `cp` carries the photo into every role copy with no
  asset path to fix. `assets/` holds only a README explaining this — there is no image file.
- `roles/<company>.html` — a byte-for-byte copy of the master with ~20 lines edited. Copies
  are independent: nothing is shared or included, so a master fix does **not** propagate.
- `home.html` — hand-maintained link hub (a `file://` page cannot list a directory). Cards
  live in `<div class="grid" id="roles">`.
- `COMPANIES.md` — the application ledger, checked *before* starting any new role.
- Layout is driven entirely by CSS classes, so tailoring is text editing, never markup
  surgery: `.title`, `.tagline`, `.profile`, `.skill-row`, `.job`/`.bullets`, `.relocation`.

Two mechanisms are easy to break and must be left alone:

- **Print geometry.** `@page { size: A4; margin: 0 }` suppresses the browser's auto header
  (date/URL) and footer (page numbers); the real margin is restored as `.sheet { padding:
  12mm }` inside `@media print`. Changing either one resurrects the browser chrome in the PDF.
- **The `roles/` path fixup.** The toolbar's "← All versions" link is rewritten from
  `home.html` to `../home.html` by a script that checks for `/roles/` in `location.pathname`.
  It works automatically in every copy — don't hardcode the path per file.

## Commands

```powershell
Copy-Item index.html roles/<company>.html     # step 2 of the workflow (PowerShell)
```

```bash
cp index.html roles/<company>.html            # same, via the Bash tool
```

Read or diff a CV file **without** pulling the 47 KB base64 line into context:

```bash
awk 'length($0) < 1000' index.html                                   # readable master
diff <(awk 'length($0)<1000' index.html) <(awk 'length($0)<1000' roles/<company>.html)
```

That diff is the review step: it should show only the levers below — `<title>`, `<body
class>`, `.title`, `.tagline`, `.profile` lead, reordered `.skill-row`s, reordered
`<li>`/`.tech` items, `.relocation`. Anything else in the diff is a bug.

Verification is manual: open the file in a browser (double-click, or VS Code Live Preview)
→ **Save as PDF** → confirm it is still **two** A4 pages with background graphics ON.

## How to tailor (the workflow)
0. **Check `COMPANIES.md` first.** If the company already has a row, don't make a second copy —
   open the existing `roles/<file>` and re-tune it instead of duplicating effort.
1. Read the job description (JD). Identify: the domain (tax / banking-fintech / healthcare-
   pharma / consumer-scale / AI), the top ~3–5 must-have skills, seniority, and location/visa.
2. `cp index.html` → `roles/<company>.html` (lowercase, kebab-case company name).
3. Edit **only** the six levers below. Leave structure, metrics, and every fact intact.
4. Set the right `<body>` class for the photo/anonymisation situation (see table).
5. **Register it on the home page.** Add one `<a class="card">` inside the `#roles` grid in
   `home.html` (remove the `.empty` placeholder once the first real card exists). Mirror the
   master card's shape: `.role` = the targeted title, `.file` = `roles/<company>.html`, `.desc`
   = one line (company + domain lever pulled), and `.tags` for the top skills / body-class.
6. **Log it in `COMPANIES.md`.** Add one row to the ledger **inside the table** (date, company,
   title, file, domain lever, body class, location/visa) so we never process the same company
   twice. Re-tuning an existing company edits its existing row — never appends a second one.
7. Reply with: what you changed (per lever), the domain lever you pulled, and **Gaps to prep**.

## The six levers you may tune per role
1. **Title** (`.title`) — mirror the JD's title when honest (e.g. "Senior Backend Engineer",
   "Java Technical Lead", "Staff Java Engineer"). Stay within what the master supports.
   Keep the `<title>` tag in sync with it (same wording, `— CV` suffix).
2. **Tagline** (`.tagline`) — surface the JD's top ~3 skills first; keep it to one line.
3. **Profile lead sentence** (`.profile`) — open by leading with the strongest match or the
   matching **domain**. Keep the rest of the paragraph; only re-front the opening.
4. **Skills rows** (`.skill-row`) — reorder rows and reorder items *within* a row so the JD's
   priorities appear first. You may relabel a row header. Do not add tools not in the master.
5. **Experience** — reorder bullets *within* a role and rephrase them toward the JD's language.
   Do not reorder the roles themselves (they are chronological). Metrics stay fixed. The
   `.tech` line may be reordered to front the JD's stack; no new tools.
6. **Relocation line** (`.relocation`) — match the role's city/visa reality (e.g. swap "Porto"
   for the actual city; adjust the visa framing for EU Blue Card vs. local work permit vs. US).

## Domain match is the biggest lever
Lead the profile and foreground the matching experience block:
- **Tax / govtech** → Taazaa / **Civi Tax** (rule engine, 50+ localities, LLM+RPA pipeline).
- **Healthcare / pharma / compliance / regulated** → **qordata** (HCP Engagement, EFPIA,
  Aggregate Spend — 1M+ users, Okta, regulated US/EU workflows).
- **Banking / fintech / payments** → **STC Bank** merchant portal (8M+ users, KYC, gRPC, Kafka).
- **AI / LLM / agentic** → Civi Tax LLM+RPA, Sellify AI (GPT-4), HanCraft side projects.
- **High-scale consumer** → STC Bank (8M+ users), qordata HCP (1M+ users).

## Two A4 pages, always
The master fits two pages. If a tuned copy spills onto a third:
- First, add `tight` to the `<body>` class — this collapses the 2014–2016 qordata Associate
  Consultant role to a single header line (pure-CSS, already wired up).
- If still over, trim adjectives from the least-relevant bullets. Never drop a whole role or
  a metric to save space.

## Photo & anonymisation — set on `<body class="...">`
| Situation                                             | class              |
|-------------------------------------------------------|--------------------|
| EU/EEA role that expects a headshot (ES, PL, DE, PT)  | *(none — default)* |
| US role, or AI-recruiter / ATS-screened role          | `no-photo`         |
| Employer asks to exclude pictures/age (e.g. Doctolib) | `no-photo anon`    |
| Tuned copy runs long                                  | add `tight`        |

`no-photo` hides the headshot; `anon` also hides the education years; `tight` collapses the
earliest role. Combine freely, e.g. `<body class="no-photo anon tight">`. The master itself
ships as `<body class="tight">`.

## Output is print-to-PDF
The ATS-safe export is the browser's **Save as PDF** button → A4, background graphics ON.
Keep everything as real, selectable HTML text.

The master already carries a secondary **"Quick download"** button that lazy-loads
`html2pdf.js` from a CDN and produces a flat *image* PDF. It is deliberately the non-default,
clearly-labelled fallback. Leave it exactly as it is: never promote it to the primary path,
never add another image-export path, and never route the main button through it.

## Don't
- Don't edit `roles/*.html` to fix a fact — fix `index.html`, then re-tailor.
- Don't touch the print CSS, the toolbar, or the metrics.
- Don't add a build step, JSON data layer, or dependencies unless explicitly asked.
