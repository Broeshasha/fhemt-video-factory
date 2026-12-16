# Script pilot — report (2026-12-16)

Model: Claude Sonnet 5.5 via Message Batches (50 % off), shared rules cached. Batch `msgbatch_01CBch96WpeaJWa36dyvDJur`.
Review sheet: `PILOT_SCRIPTS.md`. One JSON per script: `scripts/`.

## Result
- 9 of 10 scripts OK: all sympy checks pass (47/47), 100 % tashkeel on voice lines, voice lines Arabic-only,
  every source id exists in our content, lengths inside the targets.
- CH-MATH-3004-02 (maths chapter, 14 skills) hit the 20,000-token output limit before finishing -> limit raised to
  32,000. Founder decision (2026-12-16): no re-run for the pilot.
- "Numbers not in pack" flags (2 scripts): the "3" in "try 3 questions" (required end line) and "N0/4" (= N0/2/2,
  derived and sympy-checked). No invented numbers.

## Cost (real, from the batch usage)
| | cost |
|---|---|
| Pilot, 10 requests (incl. the unfinished one, $0.12) | **$0.64** |
| Chapter in 2 min (physics, SVT) | $0.075 each (maths chapter expected ~$0.13) |
| Key idea | $0.064 |
| Common mistake | $0.044 |
| Marketing | $0.045 |

## Full batch estimate (~1,200 learning + 30 marketing)
Our content: 133 chapters (102 in v2, 31 in tm), 666 skill cards, 1,814 misconceptions.
Assumed mix: 133 chapter + 666 key idea + ~400 mistake + 30 marketing.
- At pilot prices: 133 x $0.09 + 666 x $0.064 + 400 x $0.044 + 30 x $0.045 ≈ **$74**.
- Cache did not hit in the pilot (all 10 ran at the same moment, each wrote its own cache: $0.0135 each).
  For the full batch: send one warm-up request first, then the batch -> ≈ $0.013 saved per script, ≈ **$57 total**.
- Plus ~5-10 % for re-runs of failed or rejected scripts. **Budget: $60-80.**

## What our content could not source
1. "The mistake MOST students make": we have no student-answer data, only the misconception registry. Scripts say
   "a common mistake / classic trap", never a share of students.
2. Physics and chemistry real bac items: the practice exercises in v2/out for physics/chemistry are not marked as real
   bac items (no `source.type = bac`), so no real physics/chemistry bac question could be quoted. Only maths and SVT have them.
3. Chemistry has no own bac index (module 3003): SE chemistry counts come from the physics paper index (3002).
4. Pronunciation gaps (need native check, writer flagged them): becquerel «بِكْرِيل», Z / A / N letters, u «يُو»,
   v «فِي», t½, base letters A U T C G, digit-by-digit decimals (0,693).
5. Chemistry pack has no full names for H2O2 / I⁻ and no name for x_max, so the voice reads letters.
