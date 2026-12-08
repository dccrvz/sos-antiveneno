# Number hunt: how an answered candidate becomes a confirmed number (draft for Edu, 2026-12-07)

Status: **proposal, not decided.** Nothing here changes `app/hospitals.json` or the dialer.
Covers PROGRESS items sj-1 and sj-2.

The levels, the re-call script and the decisions below were drafted by a Supervisor hand-off
to Claude on 2026-12-07. That hand-off worked from the last commit, which held first-run
figures only. The figures in the next section were corrected the same day against the files
of the 29 November import.

## What is in this repo, and what is not

- Both call runs, imported through 29 November (`source_scores.md`): 1,372 of 1,602 candidates
  dialled, **100 answered by a person, covering 89 units**.
- Of those, 22 numbers were identified by the respondent as another place
  (`answered-elsewhere.json`: 9 from the first run, 13 from the second). That leaves **78
  "answered, unconfirmed"**: 36 from the first run and 42 from the second.
- Calls made after 29 November (the window ran to 2 December; 230 candidates were still to
  dial) are not in these figures yet.
- The recordings and transcripts are not in this repo. They are in the separate phone
  workspace (see the 29 November PROGRESS entry).
- The 50 calls on official numbers that were connected with speech but never read (sj-1) are a
  separate pile; the same rule below can be applied to them.

## Proposed confirmation levels

Each answered candidate gets one level after someone reads or listens to the call.

| Level | Meaning | Shown on the site? |
|---|---|---|
| **A. Confirmed** | The person said the unit's own name (or "hospital"/"pronto-socorro" in the right town) **and** the number reaches the place where antivenom is given, or a 24h reception that can transfer there. | Yes, as the unit's phone. |
| **B. Probable** | A person answered, did not say it was another place, but did not name the unit (e.g. only "alô", hung up early). | No. Re-call once with a short script to reach level A or C. |
| **C. Other place** | The person said it was another office (city hall, secretariat, company, accountant). | No. Add to `answered-elsewhere.json`. |
| **D. Same unit, wrong door** | It is the unit, but an office that closes at night (administration, billing). | Optional, marked "office hours only", never as the emergency number. |

Suggested extra conditions for level A:

1. **One confirmation is enough** when the unit name is clearly heard. No second call needed.
2. **Shared numbers:** if the same number is a candidate for two or more units, confirm it only
   for the unit that was named.
3. **Mobile numbers:** accept only if the person said they answer for the unit (not a private
   phone of an employee).
4. **Expiry:** a confirmation older than 12 months is re-checked at the next call run.
5. **Who decides:** the reader records the level and a one-line note (what was said); Edu
   spot-checks a few level A cases before the first publication.

## Re-call script for level B (short, pt-BR)

"Boa tarde, aqui é do projeto SoroJá. Esse número é do [nome da unidade] em [cidade]? Vocês
atendem picada de cobra ou escorpião 24 horas?"

## Review sheet

One row per answered candidate, both runs together:

`run (1 or 2), unit, cnes, city, state, number, source, call date, what was said, level (A–D), note`

Start from the 78 answered candidates that are not in `answered-elsewhere.json`, then add the
answered calls made after 29 November once they are imported.

## Decisions Edu needs to make

1. Accept these four levels, or change them.
2. Is one call with the unit name heard enough for level A, or should a second call confirm?
3. Should "office hours only" numbers (level D) appear on the site at all?
4. Who reads the recordings of the 78 unconfirmed answers (and the 50 skipped calls), and by when.
