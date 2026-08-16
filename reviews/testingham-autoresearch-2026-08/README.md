# Review of the testingham autoresearch thread

## Rating

Overall rating: 48 out of 100 accurate.

Equivalently, I rate the thread 52 out of 100 misleading. Zero would mean
wholly inaccurate or materially deceptive, and 100 would mean accurate,
well-supported, and appropriately scoped.

The rating applies to the thread as evidence about whether six months of
workable autoresearch accelerated public algorithmic progress. It is not a
rating of every file in the repository and it is not an assessment of the
author's intent.

The narrow observation is plausible: in matched windows around 2026-02-11,
CIFAR-10 and nanoGPT slow on the zero-floor log-runtime measure, while
Stockfish is roughly stable or slower. But the broader inference is weak.
The five panels do not share a treatment date, most have little or no
post-treatment AI exposure, one has no post-period observation, one contains a
material transcription error, and the nanoGPT headline compares a partial year
with a full year without normalizing exposure.

## Rating rubric

| Component | Maximum | Awarded | Reason |
|---|---:|---:|---|
| Claim calibration and scope | 20 | 17 | The post says "don't seem," limits itself to public leaderboards, asks for missing examples, and calls the work a vibes-based analysis. |
| Data and source fidelity | 20 | 9 | The core nanoGPT ledger is accurate, but Gurobi v13 is mistranscribed, the pending Hutter total uses the wrong convention, and the Stockfish LLM marker is attached to the wrong build. |
| Scale and rate treatment | 20 | 9 | Log axes are sensible for the runtime series, but the nanoGPT yearly comparison uses unequal exposure and no panel receives a predeclared trend test. |
| Timing and identification | 20 | 6 | There is no common intervention, AI activity starts before the proposed cutoff, and Gurobi has zero post-cutoff releases. |
| Representativeness and generalization | 20 | 7 | Five selected panels cannot identify the pace of algorithmic progress generally, and effort, attempts, compute, private work, and failed work are unobserved. |
| Total | 100 | 48 | The descriptive signal in the three frequent series keeps the score from being lower, but it does not rescue the general inference. |

The score is necessarily judgmental. A rating confined to the literal claim
that the three frequently observed charts show no obvious post-February jump
would be around 65. A rating of the stronger implied claim that autoresearch has
not accelerated algorithmic progress would be around 30.

## Main findings

1. The proposed 100-point saturation mechanism does not describe the five
   charts. None uses a native score bounded at 100. CIFAR-10 and nanoGPT optimize
   runtime at a fixed target, Hutter optimizes bytes, Gurobi uses an unbounded
   speedup factor, and Stockfish uses unbounded Elo.

2. For the two runtime charts, log runtime is already exactly the log of
   remaining error under a zero runtime floor. A positive practical floor can
   reverse the result, but the data do not identify that floor. Equal-window
   regular halving can be manufactured by fitting the floor to the same three
   endpoints.

3. Gurobi v13 is materially wrong in the repository and thread image. The
   official table reports MIP at 8.2 percent overall and 15.9 percent on hard
   models. The repository assigns LP's 0.6 percent overall result to MIP and
   calls 8.2 percent the hard-model result. Holding the other three local
   factors fixed, corrected cumulative speedup is 1.502x, not 1.396x.

4. Gurobi has no observation in the claimed six-month era. Its last release was
   2025-11-18 and releases had arrived roughly annually. Extending the line flat
   into August 2026 turns missing data into apparent post-period stagnation.

5. The cmix-lex author's pending Hutter package totals 109,650,047 bytes after
   adding its compressor, while the committee-tested build totals 109,671,639.
   Both differ from the archive-only 109,190,109 plotted in the repository.
   Their gains are 1.032 and 1.012 percent rather than 1.447 percent. The entry
   remained pending and its shared-credit allocation remained disputed.

6. The compression panel's implication about model assistance is too broad. The
   2024 fx2-cmix record used voyage-large-2-instruct embeddings in its article-order
   pipeline. The 2021 starlit record used Doc2Vec and a traveling-salesman
   optimization. These remain human-authored systems, but they are not clean
   examples of work without model assistance.

7. The nanoGPT headline compares unequal durations, but its printed calendar
   reversal is not a clean result. The arithmetic gives 2.226x per year through
   2026-07-17 versus 1.886x for 2025, but the 2025 endpoints cross a documented
   timing-rule change. The clean May 24 to December 31, 2025 segment annualizes
   to 2.155x. That is faster than carrying 2026 through the thread date at
   2.034x, but slightly slower than ending 2026 at its July 17 record. A
   post-2026-02-11 window slows sharply, so the result is endpoint-sensitive.

8. Stockfish does not reveal notable hidden acceleration, but the sign of its
   expected-score-shortfall comparison depends on the reference opponent.
   Against the source-native Stockfish 15 opponent, the thread snapshot gives
   annual reduction factors of 1.121 and 1.119. A hypothetical opponent
   137.815 Elo above Stockfish 15 makes those two paces equal; stronger
   opponents make the post pace slightly faster. Across all target offsets
   under the scalar Elo model, the thread post/prior pace ratio ranges only
   from 0.957 to 1.041. Updating through August 10 gives 1.121 and 1.125 against
   Stockfish 15 and a ratio above one for every modeled opponent. Elo differences
   and slopes themselves are invariant to any additive anchor change, while
   the nonlinear expected-score complement is not. Only the Stockfish 15 row
   corresponds to the source tests; alternatives change the opponent and
   therefore the estimand. The complement uses the formal 100 percent
   expected-score bound as zero shortfall, although attainability is not
   established under draws and the opening protocol.

9. The Stockfish chart marks the last row on the LLM commit's date, 137.27 Elo,
   rather than the credited commit's actual 139.42 Elo row. The statement "not
   an Elo record" is false on the plotted nominal Standard Elo series, although
   the 0.28-Elo nominal edge is far smaller than measurement uncertainty. There
   is no later-date interval in the thread snapshot with which to measure
   a post-LLM trend.

10. The additional reply correctly identifies a mature-task selection concern,
    but not a general numeric ceiling. The selected tasks favor public,
    longstanding, measurable frontiers. That can bias the sample toward
    saturation and omit young or private tasks. But nanoGPT began only in 2024,
    and its launch burst is better understood as frontier maturation than as a
    score approaching 100.

## Series-level verdicts

| Panel | Corrected descriptive result | Value as evidence about autoresearch |
|---|---|---|
| CIFAR-10 | Slower in matched windows on zero-floor log runtime, but the sole post-cutoff point is unacknowledged. Excluding it leaves no accepted post movement. | Low confidence and only weakly informative. |
| nanoGPT | Slower after the exceptional January burst. Unequal exposure biases the raw comparison, but the clean post-rule result changes with the 2026 endpoint. | Mixed and highly cutoff-sensitive. |
| Stockfish | Recent regression slopes are slower. Endpoint Elo pace is anchor-invariant and near constant; expected-score-shortfall pace is also near constant but its sign depends on target opponent and data snapshot. | Descriptively useful, but there is no meaningful post-LLM interval and a compilation-protocol break contaminates 2026. |
| Hutter enwik9 | Official awarded frontier is flat; the author and committee pending builds improve it by 1.032 and 1.012 percent. | Inconclusive because of sparse thresholded events, stage differences, disputed credit, protocol drift, and incomplete assistance labels. |
| Gurobi | Four release gains show no clear trend after correcting v13, whose gain is 8.2 percent rather than 0.6 percent. | Unusable for a post-January 2026 claim because there are zero post-period releases. |

## Documents

- [Scale audit](SCALE-AUDIT.md) answers the saturation and remaining-error
  question.
- [Series audit](SERIES-AUDIT.md) records the chart-by-chart findings and
  source corrections.
- [Bias register](BIAS-REGISTER.md) documents selection, timing,
  measurement, attribution, and visual biases.
- [Methods](METHODS.md) fixes the estimands, dates, formulas, and
  reproducibility boundary.
- [Primary evidence](sources/PRIMARY-EVIDENCE.md) records the external checks,
  retrieval hashes, and compact reproduction commands.
- [Thread source](sources/X-THREAD.md), [additional reply](sources/X-REPLY.md),
  and [reviewer hypothesis](sources/REVIEWER-NOTE.md) preserve the requested
  source material locally.

## Reproduction

Run the analysis from the repository root:

```sh
uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py --check
```

To regenerate the nine derived CSVs:

```sh
uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py
```

The review does not alter the original problem CSVs or charts. Corrections are
kept explicit in [source-corrections.csv](derived/source-corrections.csv) so the
audit remains distinct from a repository repair.
