# Aggregation rule

This rule turns the verifier scores and the judge scores (blind in comparative mode) into the health scorecard. It is fixed before any score exists, so no score can bend it.

## The rule

- Every product gets a whole-number score from 1 to 10 on each dimension, from the verifier and from each judge.
- Engineering cell: the median of the verifier score and every engineering judge score.
- Design cell: the mean of the verifier score and every design judge score, rounded to the nearest 0.5, with halves going up.
- Engineering mean: the mean of a product's engineering cells. Design mean: the mean of its design cells.
- Combined: 0.5 times the engineering mean plus 0.5 times the design mean.
- A product or dimension missing from any source is an error. Gaps are never filled in silently.
- Any cell where the sources differ by 2 or more points is listed as a disagreement, with its spread.

## Reading the numbers

- A judged score is good to about plus or minus 1. Do not read more precision into it than that.
- Gaps under about 1 point are ties.

## Where the rule lives

`scripts/scorecard.py` computes this rule; this file states it. Changing the rule means editing the script, and the methodology page must say so.

## What the stamp proves

The last line of the copy in the run folder is the `fixed-before-scores` stamp with its UTC time. `init-rules` writes it, and refuses to run if any score file, any file under `reports/` or `judging/`, or the copy itself already exists. So the stamp shows the rule was set before scoring began and was not stamped again afterwards.

fixed-before-scores: 2026-11-29T13:28:02Z
