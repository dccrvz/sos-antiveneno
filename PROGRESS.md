# Progress — SoroJá

| ID   | Item                                                                                    | Stage    | Updated    | Link |
| ---- | --------------------------------------------------------------------------------------- | -------- | ---------- | ---- |
| sj-1 | Edu to decide whether to re-read the 50 skipped calls (may raise the 272 answered)      | captured | 2026-11-22 |      |
| sj-2 | Edu to decide how a candidate number becomes a published number                         | captured | 2026-11-22 |      |
| sj-3 | Publish the November 22 data to the validation dashboard and private Number Hunt page   | fixed    | 2026-11-30 |      |
| sj-4 | November 25 morning hold expired after an intervening call                              | dropped  | 2026-11-30 |      |
| sj-5 | Verify new airplane hours (21:00-06:59) and empty daily list on the phone's home screen | deployed | 2026-11-22 |      |
| sj-6 | MG, RN and RS data follow-ups moved to 01/12                                            | captured | 2026-11-27 |      |
| sj-7 | Create vault "DC Cruz — SoroJá" (not created yet)                                       | captured | 2026-11-13 |      |

Dated log of every change, newest first. Each entry says what changed, why, which checks
ran, whether it was deployed, and what is still open. Format: see `AGENTS.md`.

## 2026-12-23 — Trim agent instructions to what the code can't tell you (Claude Code, Claude Opus 5.5)

`AGENTS.md` cut from 171 to ~85 lines: the project-kit block now uses the slimmed kit template
(Notion URL still kept out of the public repo), the end-of-run Notion line and generic advice
(token discipline, narrow PRs, "use the current branch") were dropped, and the validation list was
replaced by `./scripts/check.sh` plus its real gotchas. The budget/funding rule moved from the kit
block to the project rules. `GEMINI.md` is now just `@AGENTS.md`. RUNBOOK setup now states the
Python/Node versions, uses a venv (pip on managed Pythons refuses global installs), fixes the
`refresh_diff.py` call (it needs `--uf` and `--candidate`) and notes the skills are local-only.
`scripts/check.sh` comment pointed at a non-existent `check.yml`; now `ci.yml`.
Checks: `./scripts/check.sh` green in the work clone and in a clean clone set up only from the
RUNBOOK; `npm run format:check` green. Backups of the old files are outside the repo.
Deployed: no (draft PR). Open: questions for Edu listed in the PR. No item changes. Notion: pending.

## 2026-12-11 — Close PR #56, merge prettier bump #63 (Edu + Claude Code, Opus 5.5)

Edu asked for the open-PR call to be made for him. PR #56 (FAPESP outline) closed with a
comment: the application was dropped today, so the outline is obsolete (branch kept, draft v1 in
Notion). PR #57 was already closed by Dependabot and replaced by #63 (prettier 3.9.10 → 3.10.2,
dev-only, `package.json` + lock). #63 merged: all CI checks green (format, unit-tests,
dataset-validation, canonicalizer, security-config). No open PRs left.
Deployed: the merge redeploys `main` on Vercel, but nothing under `app/` changed. Notion: done.

## 2026-12-11 — Drop the FAPESP PIPE Jornada application (Edu + Claude Code, Opus 5.5)

Edu reviewed the recap and dropped the pre-proposal. The program bans salaries, and the
researcher scholarship (Bolsa PE) needs 40 h/week exclusive with no other income, so it would
not pay him. Its conditions (São Paulo research site, company ownership of results, fixed team)
also did not suit SoroJá. Priority moves to sponsorship without those conditions. Nothing was
submitted and no SAGe account was created. Draft v1 stays in Notion for reuse.
Deployed: no. Open: PR #56 (old outline) can be closed. Notion: done (task cancelled, prep page noted).

## 2026-12-10 — Prioritize proposal work over maintenance PRs (T3 Code / Codex, gpt-6-astra)

Read-only reconciliation of PRs #56 and #57 against the current Notion project and funding task. The project and proposal remain priorities, but the December 4 private proposal draft supersedes PR #56's older outline. Do not merge that outline as current guidance; its disposition awaits the owner's proposal review. PR #57 only updates the formatter and is deferred behind a blocking client dependency fix. No changes to code, public data, PR state or production; no item-stage changes. Checks: live PR metadata and private task history. The existing Notion review task now records the distinction and the next review date. Documentation-only log; no test suite needed. Notion: updated.

## 2026-12-08 — Import and review the last hunt calls, 30 Nov–2 Dec (Claude Code, Opus 5.5)

Edu asked whether the dialer runs today. It does not: it is disabled on the phone and its run
ended on 2 Dec after 32 calls, because the queue was empty. All 1,602 hunt candidates are now
dialled. Pulled the 230 new attempts (journal hash matches the phone), archived them, transcribed
203 locally and read all 47 connected transcripts. 22 people answered: 9 name or match the listed
unit, 5 do not say the place, 8 are another place. Hunt totals: 122 answered covering 113 units,
30 known other destinations, 92 identity candidates. In this repo: 8 numbers added to
`answered-elsewhere.json`; `number-hunt.html` and `source_scores.*` rebuilt. Evidence and summary:
phone workspace `outputs/call-archive/2026-12-02-review/`. Checks: dashboard totals (4,168
attempts, 394 probable humans) match 3,938 + 230 and 372 + 22. Deployed: validation dashboard
published on Edu's OK (live check: 4,168 attempts, snapshot 2026-12-08 09:51); this repo pushed
(no `app/` change). Open: sj-1 and sj-2 (confirmation rule) before any re-calls.

## 2026-12-08 — Tuesday operations review (Codex)

Reconciled four automated notices and the already logged Praia Grande community report.
Confirmed the existing red alert in production from the live JSON and rendering code;
official routing and availability were not verified. Checked MG, RN and RS official
sources; no confirmed changes, next review 2026-12-11. GoatCounter still required login
in isolated access; no metrics recorded, next check 2026-12-15.

Deployed: no. No public data, app, or Sheet changes. Notion: intake, tracker, and
analytics handoff updated.

## 2026-12-07 — Merge GitHub main into local main and push (Edu + Claude Code)

Local `main` was 5 commits ahead of GitHub and 7 behind. Merged `origin/main` (onde-estamos
page, Praia Grande community note, items table, end-of-run Notion rule). One conflict, in
`PROGRESS.md`: kept the local items table (newer stages for sj-3 and sj-4) and both sides'
entries, in date order. Checks: `./scripts/check.sh` passes. Deployed: the push redeploys
`main` on Vercel, but the local commits change nothing under `app/`, so the site is the same
as before. Notion: task updated; maintenance log pending.

## 2026-12-07 — Draft rule for confirming answered number-hunt candidates (Edu + Claude Code)

New `reports/number-hunt-2026-11/CONFIRMATION_RULE.md`: four proposed levels (confirmed,
probable, other place, same unit but office hours), a short re-call script, a review sheet
layout, and the decisions Edu still has to make (sj-1, sj-2). The levels and script come from
a Supervisor hand-off to Claude (branch `handoff/hmxdw6als03943fc1`, not merged). That
hand-off started from the last commit and so saw first-run figures only (45 answered); the
second-run files had been sitting uncommitted since 29 November. Those files and six
PROGRESS entries (25 Nov to 4 Dec) were committed first, unchanged, in 92103dc. The document
was then added by hand with the figures of the 29 November import: 1,372 of 1,602 dialled,
100 answered covering 89 units, 22 another place, 78 answered and unconfirmed (36 first run,
42 second). Checks: `git diff --check` clean; `./scripts/check.sh` passes (it failed first on
the Prettier check of `PROGRESS.md`, from one line in an older entry; formatted). Deployed: no
(docs only; nothing in `app/` changed). Not pushed: local `main` is ahead of and behind GitHub
and needs a pull first. Open: Edu chooses the rule; calls after 29 November are not imported;
the hand-off branch can be deleted. Notion: task updated; maintenance log pending.

## 2026-12-07 — Mirror all community notes into the Sheet (Claude Code, Fable 5.2)

The Overrides Sheet had no Community Notes tab, so a later Setup plus Sheet publish would have
overwritten `data/community_notes.json` with only the new rows. Created the tab and filled it
with the 12 notes that are live (11 older ones and Praia Grande), status `published`. The data
validation that Setup adds to the category column was not applied; run Setup once from the
Sheet menu. Checks: read the tab back and compared it to the JSON on `main`.
Deployed: no app or dataset change. This supersedes the "Sheet still needs the same row" line
in the entry below. Notion: done.

## 2026-12-07 — Publish community note for Praia Grande, CNES 2716097 (Claude Code, Fable 5.2)

A reader reported by email (6 Dec) that Complexo Hospitalar Irmã Dulce no longer treats
venomous-animal accidents, that care moved to the nearby Pronto-Socorro, and that scorpion
antivenom was unavailable at the time. Edu asked to publish it as a community report. Added a
`wrong_unit` note in `data/community_notes.json` (canned text, no reporter data, official
fields untouched), rebuilt both `hospitals.json`, bumped `CACHE_NAME` to `soroja-v36` and added
a test. Edited the JSON directly, as on 16 Oct; the Community Notes tab of the Sheet still
needs the same row or the next Sheet publish will drop the note. Checks: `./scripts/check.sh`.
Deployed: on merge to `main` (Vercel). Open: unverified with the hospital or the SES-SP; the
name of the Pronto-Socorro is not confirmed; reply to the reporter is drafted, not sent.

## 2026-12-04 — Draft the FAPESP PIPE Jornada pre-proposal (Claude Code)

Edu decided on 4 Dec to apply, doing the critical research himself at 24 h/week. Read the
official call (PIPE Jornada Tecnológica 2ª Rodada 2026 – Fase 1, fapesp.br/pipe/jornada-tecnologica-2026-2a-rodada-fase-1):
pre-proposal due 26/01/2027, five SAGe fields (1,500 chars each, methodology 2,000), budget in
three headings. Wrote draft v1 in pt-BR as a Notion child page of the task, using only verified
numbers with cut-off dates (official calls to 15/11, number hunt to 29/11, CNES/SINAN/SIH
reports of 15/11). No budget figures; gaps marked [LACUNA]. New flag: Bolsa PE needs 40 h
exclusive with no other pay (§5.1 e.1.4). Checks: character count of each field.
Deployed: no. Nothing submitted, no SAGe account, nobody contacted. Open: Edu to review and
answer the checklist (research site, rights, business model, clinical partner), check 11/12.
Notion: done (draft page, task, PIPE preparation page). This entry was not committed because
this log already held other uncommitted edits and the branch has diverged.

## 2026-12-04 — Friday data-quality review (Codex)

Checked Gmail by label and recovery search; no new messages or reporting gaps.
Rechecked MG and RN Ministry pages and searched official Canoas reopening sources.
No confirmed correction. Notion review and intake log updated; next check 2026-12-08.
Deployed: no. No app, dataset, or Control Sheet change. Local fast-forward remained
blocked by branch divergence; no merge or rebase was attempted.

## 2026-12-01 — Tuesday operations review (Codex)

Reconciled two automated Gmail notices and verified the Notion review and intake log.
Rechecked the official MG and RN sources and looked for Canoas reopening evidence;
no confirmed correction. Next review: 2026-12-04. GoatCounter required sign-in and
the background browser was unavailable; no metrics for November 23–29 versus 16–22.
The existing analytics task is due for review on 2026-12-08.

Deployed: no. No app or dataset change. Notion: done. Local fast-forward did not run
because the branch diverged; no merge or rebase was attempted.

## 2026-11-30 — Reconcile two dated phone tasks (Edu + Codex)

Closed the November 22 dashboard and private Number Hunt publication item from the
same-day archive and validation diary. A read-only check of the live dashboard
confirmed data through November 29. The November 29 archive describes the separate
private artifact as the prior snapshot. Dropped the November 25 morning hold. That
day's log records that the hold failed after another call. The request applied to
that morning, and the November 29 log records a 09:00 alarm for November 30.

Deployed: no. No calls, phone changes or republication. Notion project log updated.

## 2026-11-30 — Prepare sponsor selection and verify the phone evidence (Edu + Codex)

The private Notion campaign task now tracks ten sponsor prospects with verified
institutional channels, local fit and remaining qualification questions. The
sponsor overview still shows the November 22 cutoff for alternative numbers.
The disclosure task records three options and a fresh count using the last
attempt per distinct number. The official and alternative series reconcile to
3,938 attempts through November 29. The public project data and site were
unchanged. No outreach took place.

Checks included all ten institutional pages, the live overview, the private
dashboard source and the November 29 validation diary. Notion project log and
three task records updated. Edu chooses the first prospect and audience and
identifies who requested the overview. Deployment was unnecessary.

## 2026-11-29 — Download and review phone calls through 29 November (Codex)

Archived and imported 679 new candidate calls from 23–29 November without duplicates;
validated 2,037 WAV files and reviewed local Whisper drafts. Found 55 probable human
answers, including 13 explicitly other offices/departments; 42 identity follow-ups.
Updated both dashboard builds, local Number Hunt page/source scores and wrong-destination
map. Official-list results and public medical dataset unchanged. Full evidence and commands
remain in the separate phone workspace: `work/nov29-extract/` and
`outputs/call-archive/2026-11-29-review/`.

Checks: phone journal SHA-256 match; waveform count; official/hunt/date/state/mobile
browser checks; published payload matches all 3,938 attempt IDs and excludes transcripts,
audio paths and local filesystem paths. Deployed: validation dashboard only,
`dpl_8DiW3NczaUC384U1bp8FYRnALK65`. Phone unchanged; existing 23 Nov–2 Dec window and
30 Nov 09:00 exact alarm verified. Remaining: 230 candidates; identity review task in Notion
(check 1 Dec); 50 historical skipped recordings remain unreclassified.
Checks note: git diff --check passed for PROGRESS.md. Repository npm run format:check reports five pre-existing formatting issues in unrelated outreach/deep-research Markdown; those files were left untouched. See work/nov29-extract/repo-format.log. Dashboard and archive checks passed.

Git fast-forward was blocked by pre-existing branch divergence; no merge, reset or push.
Notion: diary, runbook, project and Number Hunt status updated. Review task:
https://app.notion.com/p/428eeae1044a81b6b685d9143578240a (check 1 Dec).

## 2026-11-29 — Make the existing task list visible in Supervisor (Edu + Codex)

At Edu's request, copied only the already-merged items table from origin/main
into this working copy. Kept every item ID, stage and date; preserved the active
branch, previous log text and all pre-existing unfinished files. Existing log
edits remain outside the documentation commit. No feature integration was performed.
Checks: exact merged-table comparison, Supervisor parser and preservation checks.
Deployed: no; no application code or data changed. Remaining product work retains
its recorded stage. Notion: pending (consolidated Supervisor Build log).

## 2026-11-28 — Items table for Supervisor (Claude Sonnet, Supervisor U12)

The table at the top lists open items by stage (captured, in progress, fixed, deployed, tested, dropped).
Supervisor reads it for the morning brief; update a row's Stage and Updated date when an item moves.
Drafted from the latest Open lines, Edu to trim.

## 2026-11-27 — Friday data-quality review (Codex)

Reviewed one automated preview notification; no new community report or official reply.
Rechecked primary sources for MG, RN and Canoas and compared the João XXIII contact
with the live dataset. No confirmed correction. Notion: review and intake checkpoint
recorded; MG/RN/RS follow-ups moved to 01/12. Friday analytics not scheduled.
Deployed: no. No application or dataset changes. The local fast-forward was blocked
by existing edits to this log; those edits were preserved.

## 2026-11-25 — First dial of the day moved to 10:30 (Edu + Claude Code)

On Edu's request (to keep the phone free for a Companion call), on the dialer phone only: the app was force-stopped,
`retryAt` in `shared_prefs/daily-goal.xml` set to 2026-11-25 10:30 (Brasília), and the app restarted with its
own boot receiver. Read back: alarm `NEXT` at 10:30:00. Window, queue, journal and the 14:00 window untouched.
Backup of the old file on the phone: `/data/local/tmp/daily-goal.bak-20261125.xml`. Nothing changed in this repo
or online. Result: it did NOT hold to 10:30. Call log: SoroJá dialled from 09:17:54, five minutes after a Companion call
(09:07-09:14) ended. The dialer, as the phone's call app, reacts to any call that is not its own by restarting its
run with a 5-minute delay (`interruptDaily` → `retryAt = now + 5 min`), which overwrote the 10:30. Any hold must be
re-applied after every other call on the phone (`companion-bridge/mac/hold_soroja.py`). Today's 99-call goal may not be reached
(about 1.5 h of window lost).

## 2026-11-25 — Unlisted "onde estamos" page for sponsor conversations (Edu + Claude Code)

Edu wants to send a link on the SoroJá domain instead of a PDF. New static page
`app/onde-estamos.html` (images in `app/img/onde-estamos/`), copied as-is from the private overview
artifact "SoroJá: onde estamos" (text, numbers, map and images; call data to 15/11, number hunt to
22/11). It carries no budget figure and no amount asked: value is agreed in conversation. The page
is unlisted: `noindex, nofollow` meta tag, no link from the app, no analytics script, and it is not
in the service worker precache (so no `CACHE_NAME` bump). `vercel.json` untouched.
Checks: `./scripts/check.sh` passed; page rendered headless at 1280 px and 375 px (10 images load,
no console errors, no horizontal overflow, no script tags, no currency amounts in the text).
Deployed: yes, by merging PR 58 to `main` on Edu's approval (25/11); Vercel publishes it at
`https://soroja.com.br/onde-estamos`. Rollback: standard (revert the commit).
Open: Edu to say who receives the link; nobody has been sent it. The
noindex is a meta tag only (no `X-Robots-Tag` header), so the images themselves are not covered.
Notion: done (task updated with the preview link).

## 2026-11-22 — Evening extraction, window reset on the phone, new radio hours (Edu + Claude Code)

Second extraction of the day, on Edu's request: the 99 calls of 22/11 (all number-hunt candidates,
no technical errors, 4 answered by a person). Hunt so far: 693 of 1,602 candidates dialled, 45
answered (36 with no sign of being another place), 909 left. In this repo: `source_scores.*` and
`number-hunt.html` rebuilt. Outside the repo, on the dialer phone, at Edu's request: the run window
now starts 2026-11-23 (last day still 2026-12-02) so the app's per-day list starts fresh, with the
queue and call journal untouched; airplane mode now runs 21:00-06:59 instead of 19:00-07:59; and an
SMS "call me" from Edu's number, read by the Mac over the cable, starts a call of the separate
Companion prototype during radio hours.
Checks: official totals unchanged in the rebuilt data (2,343 numbers, 272 answered); on the phone,
window values, foreground service and the exact alarm for 23/11 09:00 read back after the app
restarted; night script on the phone identical to the Mac copy; real SMS inbox read over adb.
Deployed: validacao.soroja.com.br republished on Edu's instruction to push the data (Vercel
`soroja-validacao`; live check: HTTP 200, noindex header, latestEvent 2026-11-22T17:33, audioPath
null); private Number Hunt artifact updated. Site `soroja.com.br` and `app/hospitals.json` untouched.
Unverified: the app's home screen was not opened to see the empty list; the new airplane hours are
only proven at the next 21:00 and 07:00. Open: Edu's call on re-reading the 50 skipped calls and on
how a candidate becomes a published number. Notion: done (call diary, operations page, status page).

## 2026-11-22 — Number hunt: first results, page and scores updated (Edu + Claude Code)

Edu plugged in the Samsung and asked for the new calls to be extracted and shown. Pulled the 594
attempts of 16–21/11 over USB (99 a day, no technical errors, phone journal hash-checked), all of
them number-hunt candidates. Transcribed locally and reviewed: 41 answered by a person (6.9%), in
40 units; about 9 of those were another office (city hall, health secretariat, a company), so an
answer is not a confirmed unit. By source: OpenStreetMap 6/36, CNES 20/249, CNPJ 16/308. 1,008
candidates left; the window ends 02/12. In this repo: `source_scores.*` rerun; `build_page.py` now
takes the dashboard data and `hunt-template.html` shows each candidate's call result, with a new
"Answered, unconfirmed" state for the 32 units where a person answered and did not say it was
another place. The 9 numbers answered by another office are listed in `answered-elsewhere.json` and
count as not working (a stop-time review caught that the first version counted all 41 as found). Outside the repo (dialer pilot): the call
dashboard got an "Origem dos números" switch, so candidates show without changing the official
totals (2,343 numbers, 272 answered: unchanged); a bug in the manual-review filter was fixed. It
had been hiding connected calls with real speech from the reading list; 50 such calls in earlier
batches were never read and may raise the 272.
Checks: official totals recomputed from the rebuilt data match 15/11; both pages rendered headless
(1280 px, origin switch, state filter, reset; no console errors, no overflow); prettier on the
changed docs. Deployed: no. `app/hospitals.json` untouched; validacao.soroja.com.br and the private
Number Hunt artifact not republished (waiting for Edu). Open: Edu's call on re-reading the 50
skipped calls, on republishing, and on how a candidate becomes a published number. Notion: done
(call diary, operations page, Number Hunt page, Call Center status page).

## 2026-11-19 — No budget figures in GitHub (Edu + Claude Code)

Edu's rule: budget and funding figures may live locally and in Notion, never in GitHub. Checked every
tracked file and the whole git history for the amounts: none found, in files or in any pushed commit.
Trimmed the entry below so it no longer describes the budget's make-up, and added the rule to
`AGENTS.md`. The earlier wording of that entry remains in commit e54dc29; it carries no amounts.
Checks: `git grep` and `git log -S` for the figures, prettier, `git diff --check`. Deployed: no app
change. Notion: pending.

## 2026-11-19 — Budget moved to one internal page; figures removed from materials (Edu + Claude Code)

Edu asked for a single place that explains the budget, a critical look at the 09/11 figure and
three routes, and for no outward material to carry any amount. New internal Notion page under
"3 · Patrocínio institucional / ESG": "Orçamento SoroJá 2027 — análise crítica e três rotas
(interno)". It holds the history, the analysis and three routes. Amounts and findings stay on that
page only: this repo is public.
Removed from materials: the one-pager artifact (ask box, annual budget, quotas; now "value and
format agreed in conversation") and the Notion proposal draft (budget table, per-month and
per-hospital lines, quotas, budget notes; the assumptions were moved to the budget page). The deck
had no budget figures since 11/11; the status page and press pitch never had any.
Checks: route totals recomputed by hand; one-pager rendered headless and still fits one A4 sheet;
proposal draft re-fetched, no "R$" left. Deployed: no app change. Not done: decision logs (sponsorship
page, task page, hub) keep the figures as internal history in Notion; the estimates are unconfirmed.
Notion: done (the budget page itself and the proposal draft).

## 2026-11-19 — Status page images from the deck; press pitch draft (Edu + Claude Code)

Edu found the status page's app image weak. Version 2 of the artifact
(https://claude.ai/artifact/CGfvQw4mrvsqov5if9kXwF) now uses the sponsorship deck's images: the two
real app screens, the night-road photo in a "4h+" card, six press logos and the top of the validation
dashboard. Footer notes that the road photos are AI-generated and why the logos appear. Also drafted
the press pitch in pt-BR as a Notion page under Outreach ("Pauta de imprensa — telefones oficiais dos
hospitais de soro (rascunho)"), with decisions to make before sending and what not to use yet.
Checks: headless render at 1280 and 400 px with the images in place, no horizontal overflow, no
console errors. Deployed: no app change. Nothing sent to anyone. Unverified: the live artifact itself
was not opened after publishing; the old `cover.jpg` and `app-list.png` remain as unused files in it.
Open: Edu's review of the page and the pitch; who gets the story first and whether to warn the
Ministry and secretariats beforehand. Notion: done (sponsorship task page; a "Situação do projeto —
19/11/2026" section at the top of the SoroJá hub; a 19/11 entry in the decision log of
"3 · Patrocínio institucional / ESG").

## 2026-11-19 — Sendable project status page, no budget figure (Edu + Claude Code)

Edu does not want an amount in any material yet; he wants one visual piece to send when someone asks,
showing the work done. New private artifact "SoroJá: onde estamos" (pt-BR):
https://claude.ai/artifact/CGfvQw4mrvsqov5if9kXwF. Sections: origin, the site today, 2026 timeline,
"12 em cada 100", a Brazil map with one dot per hospital coloured by call result, SIH/SINAN/CNES
findings, number hunt in progress, what is missing, ways to support (sponsorship with value agreed in
conversation, support with one state in evidence while the project stays national, institutional
support, introductions and press) and the independence rules. No budget, quotas or price per hospital.
Edu also decided: a press story on the phone findings is worth doing; state-based support is acceptable.
Checks: figures recomputed from `dashboard-data.json` (snapshot 15/11 17:33): 272 / 498 / 1,573 of 2,343
numbers match the dashboard; map has 2,087 hospitals, 1,344 with no working number (dashboard header
says 1,346 of 2,089, used in the text). Headless render at 1280 and 400 px: no horizontal overflow.
Deployed: no app change; artifact is private until Edu shares it. Unverified: the two images were
copied from the one-pager artifact and not seen in the local render. Open: Edu's review of the text,
especially the SIH/SINAN/CNES box; the old one-pager still shows the 09/11 budget figure; no export since 15/11, so
no number-hunt results yet; press pitch not drafted. Notion: done (sponsorship task page).

## 2026-11-19 — Sponsorship proposal review: advice only (Claude Code)

No app, data, deck or Notion change. Read the Notion proposal draft, sponsorship decisions, sponsor
radar, outreach plan and number hunt page, plus the call dashboard data (snapshot 15/11 17:33), and
gave Edu suggestions: per-state quotas priced per hospital, cold emails opened with the
target's own numbers, name-matching the 272 human-answer recordings, an emergency sheet per site as
counterpart, support letters from warm contacts, early source scoring of the number-hunt run.
Commit e3666f1 named by the progress guard is from an earlier session, not this one.
Checks: none needed (read-only). Deployed: no. Unverified: no export after 15/11 exists on this Mac,
so the run started 16/11 was not seen; the "zero human answers in PA, AM, RO, RR, AC" cut may be a
carrier artifact. Open: draft still says "about 2 thousand numbers" and links `educrvz`; the amount
to ask; whether to allow state quotas. Next step: Edu's choice between the per-state packs and the
name match. Notion: pending.

## 2026-11-15 — Number hunt run loaded on the Samsung; source scoring (Edu + Claude Code)

On Edu's request the Android dialer (separate pilot, not in this repo) now calls number-hunt
candidates first: 1,602 never-dialled numbers added to its queue, retries of rejected numbers
turned off (≈1% answered), and a one-time window reset so 16/11 is day 1 of 17 (last day 02/12,
99/day). Installed over the 09/11 build with the same key; read back on the phone: window
2026-11-16→2026-12-02, goal enabled, alarm 16/11 09:00. Parser fixes before loading: trunk zeros,
Receita's padded area codes and impossible area codes (all 1,602 dial-shape checked). New
`score_sources.py` rates sources and repair tricks by human-answer rate, crediting every source of a
number from the frozen `loaded-queue-2026-11-15.json` (what the phone actually got). Google Places approved
but blocked: billing is disabled on the Maps project (`fetch_places.py` ready, resumable).
Checks: app Java tests (RunWindow 28, Schedule 7, PhoneRules, RandomOrder, Recovery, Dual,
AudioHealth) pass; unchanged rebuild byte-identical to the installed APK before editing; scorer
tested on synthetic results. Deployed: phone only, no site change. Notion: done.

## 2026-11-15 — Number hunt: candidates for units with no working phone (Edu + Claude Code)

Analysis only; no app or data change. New `reports/number-hunt-2026-11/`. Joined `app/hospitals.json`
with the call dashboard (15/11 17:33): 1,543 of 2,279 units have no working number (176 with none
published, 923 where the carrier says every number doesn't exist, 431 other failures, 13 not
dialled). Sourced candidates from CNES (incl. old 7-digit landlines + leading 3, missing area
codes), Receita Federal CNPJ via BrasilAPI, earlier SoroJá versions in git (matched on CNES + name, so shared CNES codes never mix units), OpenStreetMap and
rule-based repair of dead numbers: 1,139 units now have a candidate; 1,588 never-dialled numbers in
`queue-candidates.json` (dialer queue format). 139 candidates are shared office numbers, marked.
Raw API dumps gitignored. Map: private artifact "SoroJá Number Hunt". Checks: script syntax,
`git diff --check`. Deployed: no. Open: load the queue on the Samsung; Google Places (≈US$ 50);
SAMU/state outreach; how confirmed numbers show on the site. Notion: done (page "Number Hunt —
finding numbers for units with none that work" under the SoroJá hub).

## 2026-11-15 — Analysis: SIH venom admissions vs the published list (Edu + Claude Code)

Analysis only; no app, data or process change. Read 36 months of SIH-RD (2023-07 to 2026-06,
972 files, 43.0M admissions), kept venom admissions only (T63.x / X20–X29; non-identifying
fields; raw files deleted). 65,401 venom admissions, 387 in-hospital deaths; 82.5% in a listed
unit (RS 59%, RJ 64% lowest). 180 listed hospitals admit patients but had zero bite admissions;
19 unlisted CNES codes are listed units filing under another code; 69 hospitals with ≥10 bite
admissions are in towns without a listed unit (towns matched by pin location + name, after name-only matching gave false gaps). Report: `reports/sih-admissions-2026-11/`.
Checks: prettier, `git diff --check`, CSVs free of e-mail addresses. Deployed: no.
Open: Edu's decisions on the Notion page. Notion: done ("SIH hospital admissions for venomous
bites vs the published list — analysis (2026-11-15)" under "improve data quality").

## 2026-11-15 — Analysis: open data sources and CNES pin cross-check (Edu + Claude Code)

Analysis only; no app, data or process change. Reviewed the Brazil Open Data Index (144
sources) for SoroJá: CNES, IBGE boundaries, SINAN and SIH are the useful ones. Pilot with a
read-only `scripts/check_cnes_pins.py` (+ tests) in `reports/cnes-pin-check-2026-11/`: 1,764 of
2,279 pins within 1 km of CNES; 200 more than 5 km off; 6 live pins outside their own town
(worst: Barão de Grajaú/MA, 345 km, tier 1); 19 units carry another facility's CNES code.
`.gitignore` covers the cached IBGE meshes. Checks: pytest suite (70 passed), prettier,
`git diff --check`. Deployed: no. Open: Edu's decisions listed on the Notion page (pins, CNES
codes, whether to adopt the checks). Notion: done (page "Open data sources and CNES pin
cross-check — analysis (2026-11-15)" under "improve data quality").

## 2026-11-15 — Sponsorship deck and one-pager: phone check at 100% (Edu + Claude Code)

The call dashboard snapshot from 15/11 17:33 shows the whole dialer base done: 2,343 of 2,343
numbers dialled (2,566 calls including retests, across 2,089 hospitals). Results: 272 (11.6%) answered
by a person, 498 reached but not confirmed, 1,573 failed. In 1,346 of 2,089 hospitals, no number reached
anyone. Updated the deck "SoroJá 2027 — Proposta de patrocínio": slide 7 now says all 2,343 numbers;
slide 8 has a new dashboard screenshot and São Paulo map, SP 68/91/117, data to 15/11. Updated the
"Resumo SoroJá 2027" one-pager: the call band and the source line. The "12 em cada 100" headline still
holds. Checks: figures recomputed from `dashboard-data.json` match the dashboard header; the one-pager
still fits one A4 sheet in a headless render. Deployed: no app change. On Edu's yes, validacao.soroja.com.br was
republished with the 15/11 snapshot (Vercel `soroja-validacao`, dpl_9oUCwnWTuxTikuybLML5CU5h3E9f); live
check: HTTP 200, noindex header, latestEvent 2026-11-15T17:33, audioPath null. Notion: pending.

## 2026-11-15 — Research: what makes a PEA special, and better data sources (Edu + Claude Code)

New `reports/hospital-value-2026-11/FINDINGS.md`. Read NT Conjunta 127/2026 (PEA definition,
PEACA/PEASA, minimum requirements, states own the list). Profiled all 2,252 published CNES codes via
the CNES API: 77% general hospitals, 88% 24h; 107 deactivated or missing. Compared SINAN 2024 microdata
by municipality: 91% of antivenom cases fall in a listed municipality; 154 municipalities with ≥5 cases
have no listed unit (incl. Bento Gonçalves/RS); 206 listed municipalities had zero. RJ state list
(OuvERJ) matches federal 33/33. No app or data change. Checks: `git diff --check`.
Deployed: no. Open: LAI request for SIES/SI-PNI per-unit data; re-verify the 107 CNES-inactive units.
Notion: pending.

## 2026-11-14 — Repo transferred to dccrvz/sos-antiveneno (Edu + Claude Code)

Edu decided to move SoroJá under the D.C. Cruz org for funding (FAPESP PIPE opens
2026-11-16). On his yes, the repo was transferred with `gh api POST .../transfer`:
`dccrvz/sos-antiveneno`, still public, same repo ID 76060342; `educrvz/sos-antiveneno`
301-redirects there. Pre-checks: dccrvz is an org with Edu as owner; no name clash;
no Actions secrets, variables, webhooks or deploy keys; Vercel project `soroja` has no
env vars or deploy hooks. Local remote now `git@github.com:dccrvz/sos-antiveneno.git`.
Repo links updated in the site footer, privacy and terms pages (CACHE_NAME → v35),
PRIVACY/TERMS, AGENTS, docs and Apps Script comments. ADR 0005 supersedes ADR 0004.
project-kit registry updated (dccrvz/project-kit 572c55c).
Checks: prettier on changed files, `git diff --check`.
Deployed: yes. The Vercel GitHub app was installed on dccrvz (only `sos-antiveneno`) and
`vercel git connect` linked project `soroja` to `dccrvz/sos-antiveneno` (prod branch
`main`); this commit was pushed to confirm auto-deploy to soroja.com.br.
Open items: mint a new
fine-grained PAT (resource owner dccrvz) for the Apps Script and set script properties
`GITHUB_TOKEN` + `GITHUB_REPO=dccrvz/sos-antiveneno`. Never create a repo named
`sos-antiveneno` on educrvz. Notion: done (task page log, Projects row).

## 2026-11-13 — Adopted into the project-kit standard (project-kit adopt-project)

Canonical folder: `~/Documents/03 Software & AI/SoroJá` → repo https://github.com/educrvz/sos-antiveneno.
Other copies found (not the live home, marked with STALE_COPY.md):

- `~/Documents/Codex/2026-10-13/task/soroja-fix`: 38% identical, 0 files only there, 0 changed and newer there
- `~/Documents/Codex/2026-08-14/https-github-com-educrvz-sos-antiveneno/work/sos-antiveneno`: 35% identical, 0 files only there, 0 changed and newer there
  Added: .env.example, GEMINI.md, PROGRESS.md, docs/CONTEXT.md, docs/ISSUE_TEMPLATE.md, docs/RUNBOOK.md, docs/decisions/0001-one-project-home.md, docs/decisions/README.md, docs/decisions/_TEMPLATE.md, scripts/check.sh.

Merged: .gitignore (+19 rules); AGENTS.md (kit rules appended; SoroJá rules take precedence).

Also in this change (Claude Code, project-home adoption session):

- `scripts/check.sh` runs the same checks as `.github/workflows/ci.yml` (canonicalizer
  self-test, pytest, dataset validation, app-contract freshness, prettier on tracked
  files). No separate `check.yml` was added: `ci.yml` already gates `main`. Result: pass.
- Filled `docs/CONTEXT.md` and `docs/RUNBOOK.md` (deploy, rollback, refresh, secrets by
  name), added ADRs 0002 (public repo) and 0003 (layered data), reconstructed the history
  below from git, and wrote `docs/NOTION_UPDATE.md`.
- `.gitignore`: kit rules merged, but `build/` is NOT ignored (pipeline outputs are
  tracked); `reports/**/cnes_raw.json` ignored (CNES dumps contain staff e-mails).
- Committed today's November reports: `reports/phone-validation-2026-11/` (without
  `cnes_raw.json`) and `reports/public-corrections-2026-11/`.
- Not copies, left unmarked: the Android call pilot (separate repo
  `educrvz/soroja-phone-verification` + Codex outputs), `~/Downloads/soroja_auditoria_para_edu (1)`
  (external audit letter, April 2026), `03 Software & AI/AI/Gemini/SoroJa` (early notes),
  LinkedIn copy folders, `Codex/2026-10-22/soroja-phone-validation` (QR images only).
- Repo stays at `educrvz/sos-antiveneno`: Edu decided not to move it to `dccrvz` (ADR 0004).
  Deployed: no app change (docs, check script, reports only). Notion: pending (connector down; see docs/NOTION_UPDATE.md).

## 2026-11-13 — Phone validation sample and public-corrections finding (Claude Code)

Two research sessions, outputs in `reports/phone-validation-2026-11/` and
`reports/public-corrections-2026-11/`. Phones: 12% strict failure, 48% without an
independently confirmed number (n=50); 24 units in `call_list.csv`. Corrections: 18/20
verified reports confirmed; 81% of federal units in PR/ES/PE/RN differ from state lists.
Deployed: no. Notion: pending.

## 2026-10 — Call verification and state reconciliations (git history)

Carrier dialing pages (`app/ligacoes-vivo.html`, `ligacoes-claro.html`) and sourced
alternative contacts for the call retry batch (3704f2a, 5c8c1a4). PR and PE
state-vs-federal reconciliations (reports dated 2026-10-09). Araruama pin fix, Rio
Paranaíba community alert. Privacy page discloses GoatCounter collection; BA/SP
2026-07-03 verification documented (#52). Separate Android call pilot built in Codex.

## 2026-08 to 2026-09 — RJ refresh, official corrections, repo stays public (git history)

RJ refreshed from the 2026-07-03 Ministry PDF; BA/SP 2026-07-03 verification. SES-RS
temporary unit attribution (#42), São Domingos pin (#45), Ministry PDF hash refresh
(#47), Pix donation option. 2026-08-03: decision to keep the repo public and open source
(ADR 0002).

## 2026-06 to 2026-07 — Hardening and contributor path (git history)

Security policy (#18), contributor guide (#13), external refresh hand-off docs (#22),
CI fix for the Ministry update checker (#8), manual-triage reconciliation (#11), tests
for the override validator, community notes always visible. July: 25-UF field-change
review against the 2026-07-03 PDFs.

## 2026-05 — Community notes and diff-aware refresh (git history)

Community notes per CNES (several MG/SP units), Secretaria-attributed notes,
`refresh_diff.py` diff-aware refresh to protect overrides (ADR 0003). An offline
pre-cache change was reverted (2026-05-10).

## 2026-04 — Launch (git history)

2026-04-12 data pipeline for the PESA PDFs; 2026-04-14 UI redesign for emergency use;
2026-04-19 Google geocoding pipeline rebuild, 2,137 units published; 2026-04-20
Google-Sheet overrides via Apps Script; 2026-04-21 external audit by a physician
(kept outside the repo); 2026-04-22 dark theme, per-card mini-maps, footer tribute.
The repo itself dates from a 2016 placeholder (3 commits).
