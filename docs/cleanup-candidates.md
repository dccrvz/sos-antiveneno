# Cleanup candidates (dead-code audit, 2026-12-23)

**Status: recommendation only. Nothing has been deleted.** Consider these items when you next work on
this project. Re-check each item before acting on it: the evidence below was gathered on commit
`5a08070` on 2026-12-23 and may have drifted.

- **Proven**: no imports, dynamic references, scripts, CI or scheduled jobs, or callers in Edu's other repos
  and skills were found.
- **Unproven**: it looks dead, but something is still missing (usually a deployed route, a manual use, or Edu's
  confirmation). Close that gap first.
- **Retired AI models**: these need an upgrade, not a deletion.

## How to remove an item without losing history

1. **Tag before deleting.** On the last commit that still has the files, run
   `git tag -a archive/<yyyy-mm>-<topic> -m "<what, why, audit date>"` and then `git push origin --tags`.
   A tag keeps the files reachable even if branches change later.
2. **One small PR per item.** Run the tests before and after. In the PR description, and in `docs/ARCHIVE.md`
   (create it if it doesn't exist), record the tag, the paths and the restore command:
   `git checkout archive/<tag> -- <path>`.
3. **Large binaries and data** that someone may still want: attach them to a GitHub Release on that tag
   (or move them to Drive) instead of keeping them in the tree. Deleting files from the tree does not make
   the clone smaller. Only a history rewrite does that, and it is not recommended.
4. **Docs that carry useful history**: move them to `docs/archive/` with a one-line "superseded by …"
   header instead of deleting them.
5. When an item is done or rejected, update this file and add a `PROGRESS.md` entry.

The cross-repo summary of all 51 repos is in Edu's Notion task "Dead-code cleanup across all repos".

## Findings

- **Tests:** `python3 -m pytest -q scripts/tests/` gives **64 passed** (0.7 s). The full `scripts/check.sh` was not run because it would run `npm ci` and rebuild.
- **Deploy:** Vercel, static. `vercel.json` has `"outputDirectory": "app"` and production is soroja.com.br (RUNBOOK).
  There is also a daily GH Actions cron `check-ms-updates.yml` and the workflow `rebuild-hospitals-on-override.yml`.

### Proven

| #   | candidate (paths)                        | category                         | lines removed | risk | proof                                                                                                                                                                                                                                                                                                                                                                                                                      |
| --- | ---------------------------------------- | -------------------------------- | ------------- | ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | `scripts/classify_geocode_quality_v2.py` | replaced feature (v1 next to v2) | 344           | low  | `git grep classify_geocode_quality_v2` matches nothing outside the file. `refresh_dataset.sh` stage 08 and `docs/PROCESS.md` §8 run only `classify_geocode_quality_v3.py`. v3 still reads v2's old outputs (`build/geocode_auto_accept.csv` etc., v3 lines 49-52, 462), but only for the v2→v3 diff report, and those CSVs stay committed. Not used by CI, check.sh or tests. Last touched 2026-06-25. No outside callers. |
| 2   | `scripts/regeocode_hidden.py`            | unused one-off script            | 132           | low  | The docstring says "Ad-hoc geocode pass for a list of row_ids". `git grep regeocode_hidden` matches nothing outside the file: no workflow, no refresh stage, no doc, no test. `places_lookup_hidden.py` replaced it the same day (2026-04-20). No outside callers.                                                                                                                                                         |
| 3   | `PDF_DOWNLOAD_INSTRUCTIONS.md`           | stale doc                        | 124           | low  | These are manual "Claude Computer" steps that save PDFs to `data/pdfs/`. The pipeline now uses `Docs Estado/` (`check_updates.py:47` `PDF_DIR`), and `check_updates.py:94` `PDF_DOWNLOAD` downloads the PDFs automatically. `git grep PDF_DOWNLOAD_INSTRUCTIONS` matches nothing, and `git grep data/pdfs` matches only this file. Unchanged since the first commit (2026-04-12).                                          |

### Unproven (looks dead, can't prove)

| candidate                                                                                                                           | why it looks dead                                                                                                                                                                                 | what's missing to prove it                                                                                                                                                                                                                                                                |
| ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `scripts/build_hidden_triage.py` (385) + `scripts/places_lookup_hidden.py` (398)                                                    | One-off "hidden rows rescue" tools from 2026-04-20. Not in `refresh_dataset.sh`, CI, tests or PROCESS.md. Only `build_hidden_triage` refers to `places_lookup_hidden`, and only in its docstring. | They are manual tools that call the paid Places API and may be reused at the next refresh. Edu needs to confirm whether hidden-row triage is now done through the Sheet/override layer.                                                                                                   |
| `app/ligacoes-vivo.html`, `app/ligacoes-claro.html`, `app/call-list.js`, `app/call-list.css`, `app/call-list-data.js` (1,185 lines) | Dialing pages for the phone-verification "number hunt", which PROGRESS says is finished ("all 1,602 dialled").                                                                                    | These are public pages that `app/sw.js` precaches. Bookmarks or volunteers may still open them. If removed, `CACHE_NAME` must be bumped.                                                                                                                                                  |
| `reports/number-hunt-2026-11/` (2.3 MB; `number-hunt.html` 579 KB, `queue-candidates.json` 534 KB)                                  | The campaign is over and only PROGRESS.md refers to these files.                                                                                                                                  | They may be kept on purpose as an evidence and audit trail. Ask Edu whether to archive them.                                                                                                                                                                                              |
| root `hospitals.json` (1.44 MB, byte-identical to `app/hospitals.json`)                                                             | A duplicate that `build_app_hospitals_json.py` calls a "legacy path".                                                                                                                             | **It is still used.** `scripts/sheet/Code.gs:33` fetches `raw.githubusercontent.com/dccrvz/sos-antiveneno/main/hospitals.json`. Point Code.gs at `app/hospitals.json` first, then drop `OUT_ROOT`, the root file and the paths in ci.yml, check.sh and rebuild-hospitals-on-override.yml. |
| `docs/community-reports-plan.md` (438)                                                                                              | A proposal from 2026-04-21 for `app/community_reports.json`, a file that was never built. `data/community_notes.json` took its place.                                                             | PROCESS.md:550 still points to it for the category list. Move that list into PROCESS.md first.                                                                                                                                                                                            |
| `build/` (18 MB of committed intermediates)                                                                                         | Generated by the pipeline.                                                                                                                                                                        | Not a candidate. `rebuild_final_artifacts.py --check` (CI) and the v3 stages read these files. Changing that is a pipeline decision, not hand deletion.                                                                                                                                   |

---
