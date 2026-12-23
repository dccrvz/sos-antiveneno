# SoroJá — instructions for AI tools and people

`GEMINI.md` imports this file. `CLAUDE.md` is local-only and git-ignored: it imports this file and
holds the private operational IDs (Sheet IDs, Notion URLs) that must stay out of this public repo.
Edit rules here only.

<!-- project-kit:start -->

Repo: https://github.com/dccrvz/sos-antiveneno · Notion: SoroJá hub (URL in the local `CLAUDE.md` and the project-kit registry; kept out of this public repo) · Secrets vault: DC Cruz — SoroJá · Registry: `soroja` in `dccrvz/project-kit`

## Start here

1. Live copy check: `.project-home.json` must exist and its `repo` must match `git remote get-url origin`.
   If you find `STALE_COPY.md`, stop and work in the path it names.
2. `git pull` first. Other people and AI sessions push here.
3. Read `docs/CONTEXT.md`, `docs/RUNBOOK.md` (commands, deploy, secrets) and the top of `PROGRESS.md`.

## Hard rules

- Secrets live only in the vault (DC Cruz — SoroJá) and the git-ignored `.env`. New secret: add the key
  (no value) to `.env.example` and a row to the RUNBOOK secrets table, then ask the human for the value.
- No real client or personal data in git, tests, fixtures, logs, screenshots, issues or PR bodies.
- `./scripts/check.sh` must pass before any deploy. Deploy and roll back only as `docs/RUNBOOK.md` says;
  back up first when a change touches production data or the schema.
- Ask the human before anything irreversible or outward-facing (deleting data, prod schema, messaging
  real customers, spending, access changes).
- Docs disagree with code: trust the code, fix the doc in the same commit. Lasting choice: new ADR in
  `docs/decisions/` (never rewrite an old one; supersede it). Keep `docs/leader/` true if it exists.
- Code and commits in English; user-facing copy in the client's language.

## PROGRESS.md

Add an entry at the top in the same commit as the change:

```
## YYYY-MM-DD — short title (name + AI tool)
What changed and why. Checks run and results. Deployed: yes/no (commit, where).
Open items; `no item changes` if the items table didn't change. Notion: done/pending.
```

If `PROGRESS.md` has an items table under the H1 (`ID | Item | Stage | Updated | Link | …`), update the row
in the same commit when an item changes stage. IDs are `<slug>-<n>`; stages: captured, in progress, fixed,
deployed, tested, dropped (pt-BR equivalents accepted). External waits stay `in progress` with
Waiting on and a Review date (`YYYY-MM-DD`). The progress guard hook checks this table.
<!-- project-kit:end -->

## Rules specific to this project

Public repo, real emergency use (people bitten by snakes and scorpions rely on it).

- **Check:** `./scripts/check.sh` runs everything CI runs (pytest, dataset validators, app-contract
  rebuild, prettier). Needs Python 3 with `pytest` and Node for prettier (`npm ci`);
  `SKIP_FORMAT=1 ./scripts/check.sh` skips prettier. It rewrites `app/hospitals.json` and
  `hospitals.json` and fails if they changed: commit the rebuilt files.
- **Never run `./scripts/refresh_dataset.sh` casually:** it calls paid Google Maps APIs and needs
  `GOOGLE_MAPS_API_KEY`. Dataset refresh steps live in `docs/PROCESS.md`.
- Gate every state promotion with `scripts/refresh_diff.py --uf <UF> --candidate extracted/<UF>.new.json`.
  pdfplumber table extraction silently drops rows: cross-check against raw PDF text.
- Do not hand-edit generated files (`build/`, `reports/`, both `hospitals.json`); rerun the owning script.
  Unexpected changes in row count, CNES, UF, source date, coordinates or publish policy are blockers.
- Ministry of Health PESA data is the canonical layer. `data/location_overrides.json` and
  `data/community_notes.json` are traceable layers on top; never fold them into `extracted/`.
- Never key an override by a CNES shared by several units (e.g. `2115786`, three MG units); fix the
  source extract instead.
- Bump `CACHE_NAME` in `app/sw.js` whenever a precached app file changes, or users keep stale data.
- Verify production with a cache-busted request to `https://soroja.com.br` (commands in RUNBOOK),
  never `raw.githubusercontent.com`.
- `app/hospitals.json` and `hospitals.json` are ~1.4 MB each: search them (`rg`, `python3 -c`), don't read them whole.
- Geolocation stays on the device: never send, log or store precise location. No cookies, tracking
  pixels or analytics beyond the existing cookieless GoatCounter. Keep the `vercel.json` CSP, frame,
  referrer and geolocation headers (`scripts/tests/test_security_config.py` enforces them).
- Read `PRIVACY.md` and `TERMS.md` before touching privacy, emergency wording, geolocation, the
  service worker, CSP, forms or public data collection.
- Emergency copy stays conservative: call SAMU 192 or Bombeiros 193 and confirm with the hospital/CIATox
  before travelling. App copy is pt-BR; code, docs, commits and PRs are en-US.
- Keep the app vanilla HTML/CSS/JS; ask before adding a dependency.
- Never publish reporter names, phone numbers or raw report text (LGPD-minimal).
- Never commit budget or funding figures (amounts, salaries, fees, price per hospital), including in
  `PROGRESS.md`, commits, PRs and issues. They stay in Notion and local files (Edu's rule, 2026-11-19).
- Preserve the footer tribute to Bernardo de Lima Mendes in `app/index.html` verbatim; flag any PR that
  removes or rewords it.
- Product name SoroJá, repo `sos-antiveneno`: don't rename either. The repo stays public and open source
  (ADR 0002); don't add a root `LICENSE` without asking.
- Public contact is `contato.soroja@gmail.com`; never restore personal WhatsApp links.
- Conventional Commits with a scope (`docs(progress): …`); one purpose per PR.
