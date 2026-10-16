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
- **Completed / decisions:** No pending handoff.
- **Verification:** Not applicable.
- **Next steps / blockers:** None.
