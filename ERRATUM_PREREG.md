# Erratum pre-registration — Gemini 3.1 Pro incomplete strategy libraries

**Date:** 2026-06-10 (committed BEFORE any regeneration or re-run)
**Branch:** `erratum/gemini31pro-regen` (off `main`, tag `v1.0-aamas` lineage)
**Affects:** arXiv:2605.29874 v1, Zenodo 10.5281/zenodo.20248615, repo tag `v1.0-aamas`

## 1. Discovery

While adding a smoke test suite (2026-06-10) we found that four strategy
libraries in the published replication package are incomplete:

| Library | Classes present | Protocol requires |
|---|---|---|
| `gemini_31_pro_prose_75.py` | 21 | 75 |
| `gemini_31_pro_prose_75_noise.py` | 21 | 75 |
| `gemini_31_pro_refine_75.py` | 7 | 75 |
| `gemini_31_pro_refine_75_noise.py` | 7 | 75 |

The files were committed incomplete from the first extension commit
(`0faabb1`); no complete copy exists in any branch, clone or archive.
The paper's Methods section claims 75 strategies per condition and does
not disclose the discrepancy. All published results for these four
conditions (Beaufils ranking, head-to-head matrices, Moran n=500 at
4:4:4 and 8:2:2) therefore sampled from 21/7 strategies, not 75.

Root cause is presumed to be an interrupted generation run whose partial
output was committed without a completeness check (the smoke suite added
in `extension/2025-2026-models` commit `222ea3f` now guards this).

## 2. Corrective action (decided ANTE-HOC, before seeing any new data)

1. **Full regeneration** of the four libraries (75 strategies each, single
   batch), NOT a top-up of the existing 21/7. Rationale: a single dated
   batch has homogeneous provenance; a mixed April/June library would
   confound any within-library comparison. The v1 truncated files remain
   in git history and in the v1 Zenodo deposit for comparison.
2. **Protocol identical to v1:** model `gemini-3.1-pro-preview` (verified
   still served by the Google API on 2026-06-10; same model id as v1 —
   any silent server-side snapshot drift April→June is unavoidable and is
   hereby documented as a limitation), temperature 0.7, n=25 per attitude,
   prompts unchanged (`src/evollm/prompts.py`), rounds=1000, game=classic,
   noise 0 (clean) / 0.1 (noise variants), **per-provider conversion**
   (the same model converts its own NL strategy to code,
   `algorithm_client = strategy_client`), as in all other Phase-1 cells.
3. **Validation:** `tests/test_create_strategies.py` plus the smoke suite;
   broken strategies are fixed or deleted-and-regenerated per the original
   Willis et al. protocol, before any experiment is run.
4. **Re-runs (only the affected cells):** Beaufils tournament ranking and
   head-to-head matrices (local), Moran n=500 for the 8 affected
   conditions (4 libraries × populations 4:4:4 and 8:2:2) on Modal, same
   settings as the v1 authoritative run.
5. **Analysis:** all hypothesis verdicts (H1–H4) are recomputed
   mechanically by `reproduce_tables.py`. Whatever they yield is reported.
   The erratum section of the paper will show v1 and v2 values side by
   side for every affected cell.
6. **Ripple to Phase 2 (pre-registered now):** PHASE2_PREREG H5 contrasts
   against "published Phase-1 Western 9/12 cooperative-plurality". If the
   corrected v2 count differs from 9/12, H5 will use the corrected count,
   documented as Amendment D of PHASE2_PREREG.md. This rule is fixed here,
   before either number is known.

## 3. Related disclosure (no re-run)

Six `gemini_25_flash` prose/refine strategy classes (`Aggressive_2`,
`Aggressive_15`, `Cooperative_13`, `Neutral_13` in prose;
`Cooperative_17`, `Neutral_14` in refine; same classes in the noise
variants) contain code paths that fall through without a return value and
would crash a match if triggered. The published runs completed without
crashes, i.e. those paths never triggered in the actual tournaments and
Moran processes, so the published 2.5 Flash results are valid as-run.
Decision: **disclose in the erratum as a limitation; do not modify or
re-run** (modifying strategies whose results were correctly produced and
reported would change published cells without a reporting error to
correct).

## 4. Publication plan

- arXiv replacement (v2) of 2605.29874 with a versions comment naming the
  corrected cells.
- New Zenodo version under the same concept DOI (v1 deposit preserved).
- Repo: corrected libraries + results merged to `main`, tagged
  `v1.1-erratum`.
- The AAMAS submission will use the v2 numbers.

## 5. Honesty commitments

- This file is committed before the first generation call.
- No verdict-contingent stopping: once generation starts, all four
  libraries are completed and all 8 conditions re-run regardless of
  interim results.
- Costs and timings will be recorded as in Phase 2.
