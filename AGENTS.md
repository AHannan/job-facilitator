# Repository Guidelines

## Project Structure & Module Organization

This repository is a static HTML CV tailoring system. `index.html` is the master CV and source of truth; `roles/<company>.html` contains independent application copies. `home.html` is the manually maintained navigation hub, and `COMPANIES.md` tracks applications. `CLAUDE.md` documents the detailed tailoring workflow. Pages keep CSS and JavaScript inline; the headshot is embedded as a base64 data URI. `assets/README.txt` explains the image setup.

## Build, Test, and Development Commands

There is no build step, package manager, automated test suite, or lint command. Use PowerShell from the repository root:

```powershell
Start-Process ./home.html                       # Open the CV library
Copy-Item index.html roles/example-company.html # Create a role copy
Start-Process ./roles/example-company.html      # Preview the tailored CV
git diff --stat                                # Review changed files
```

Use the browser's primary **Download PDF** action to open print-to-PDF. Select A4 paper and enable background graphics.

## Coding Style & Naming Conventions

Match the existing two-space indentation in HTML, inline CSS, and JavaScript. Use lowercase, kebab-case role filenames, such as `roles/example-company.html`. Preserve existing CSS classes and page structure. Do not introduce dependencies, shared imports, or a data layer without an explicit request. Preserve print geometry, toolbar behavior, and the automatic `../home.html` link adjustment for role pages.

## Testing Guidelines

Verification is manual; no coverage threshold or test naming convention exists. Preview each changed page, verify library links and body-class behavior (`no-photo`, `anon`, `tight`), and confirm print preview produces exactly two A4 pages with selectable text. Review the diff for unintended changes to facts, metrics, layout, or the embedded image.

## Tailoring & Data Safety

Check `COMPANIES.md` before creating a role; update an existing application instead of duplicating it. Tailor only supported wording, ordering, and relocation details. Never invent claims or change metrics; report missing qualifications as **Gaps to prep**. Register new copies in both `home.html` and the ledger. Correct facts in the master before re-tailoring copies.

Never open, search, or read `DO-NOT-READ/`. Treat `info.txt` as private scratch data; never copy its contents into pages or commits.

## Commit & Pull Request Guidelines

History uses short, informal subjects such as `update` and `CV`; no enforced convention is evident. Prefer concise, descriptive imperative subjects such as `Add Primion tailored CV`. PR descriptions should identify affected pages, summarize tailoring changes and gaps, and record browser/print checks. Include screenshots for visual changes and link relevant issues when available.
