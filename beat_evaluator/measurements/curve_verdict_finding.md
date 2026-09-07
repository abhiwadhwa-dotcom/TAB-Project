# Can the beat-by-beat curve give a verdict on its own? — measured 2026-09-07

**Question.** An arc that matches no template gets 17 verdicts instead of 25 — the eight that
need a named shape go quiet. The curve covers every beat of every arc but returns no verdict,
because nothing in the corpus says what a curve should do. Could the corpus's own outcomes say
it instead?

**Method.** The beat-by-beat curve was read for all 127 corpus scripts with the SAME reader the
tool runs on a submission (`corpus_curves.py`). Every one returned a complete curve — 127 of 127,
no partial reads. Each script's median Normalized CPI was taken from the shared script CSV;
coverage was complete. Seventeen shape-independent traits were derived and tested
(`curve_verdict.py`).

**The test, and why it is that test.** Abhi's framing: many scripts have good CPI and they do not
share a curve, so "follow the winning curve" would be false. A trait therefore had to (1) show the
cheap scripts CONVERGING on it and (2) put the dear scripts outside that band more often than
chance. Three controls ran alongside the real traits: a PLANTED trait built from CPI (must pass —
it did, 0.1%), a RANDOM trait (must fail — it did, 42.6%), and BEAT COUNT (did not separate, so
length is not driving the others).

## Result: the hypothesis fails at the standard required

**Sixteen of seventeen traits are indistinguishable from noise.** Three real traits scored at or
below the RANDOM control. How much of the arc the listener spends leaning in, the longest
slackening run, the number of turns, whether it ends rising — none separates cheap from dear.

**One trait is suggestive and does not clear the bar: where the arc makes its final turn.**

| cut | cheaper scripts turning on the very last beat | dearer scripts | by luck |
|---|---|---|---|
| all 126 (CPI includes unreliable figures) | 36% | 67% | 0.7% |
| the same, with length held constant | 40% | 60% | 5.2% |
| the 50 with trustworthy spend, lengths matched | 24% | 48% | 15.4% |

The direction is the same in every cut and the effect roughly doubles each time. It never clears
significance on the data we trust, and one of four length bands reverses. **Suggestive, not
established. It cannot produce a verdict today.**

## What this means

The curve stays a description. The tool must not tell a writer their final turn is misplaced on
the strength of this.

**The bottleneck is the same one that caps the router.** Only 50 of 127 scripts carry a cost
figure with enough spend behind it to be primary evidence, and 74 read scripts sit placed in
neither the winner shapes nor the failure records. Both the routing ceiling (75%, unmoved by six
different changes) and this measurement are limited by corpus volume, not by tool design.

**If the corpus grows, re-run `curve_verdict.py` first.** The instrument, its controls and the
127 curve readings are kept here so the re-run costs nothing but the analysis.
