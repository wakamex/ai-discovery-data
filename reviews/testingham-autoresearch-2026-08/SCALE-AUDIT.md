# Scale, saturation, and remaining-error audit

## Direct answer

The proposed source of bias is real in general but does not match these five
panels. None of their native metrics is bounded at 100.

- CIFAR-10 is seconds to a fixed accuracy.
- nanoGPT is minutes to a fixed validation loss.
- Stockfish is Elo relative to a fixed opponent.
- Hutter enwik9 is total compressed bytes.
- Gurobi is a cumulative speedup factor.

CIFAR-10 and nanoGPT do contain percentages in their task definitions, but 94
percent accuracy and the target loss are stopping criteria. The optimized
quantity is runtime, not a score rising toward 100.

The runtime plots already use logarithmic axes. If zero is treated as the
runtime floor, log runtime is exactly log remaining error. Replacing a
normalized score with `100 - score` therefore reproduces the same pace rather
than exposing a hidden acceleration.

A positive practical runtime floor changes the conclusion, sometimes sharply.
But that floor is not known from the leaderboard. Fitting it after seeing the
three endpoints can manufacture regular halving and does not establish that
regular halving is real.

## Why a 100-minus-score transform can be redundant

Suppose a lower-is-better cost `y` is converted to a score relative to baseline
`y0`:

```text
score = 100 * (1 - y / y0)
```

Then:

```text
100 - score = 100 * y / y0
log(100 - score) = constant + log(y)
```

The complement is just the original cost under constant rescaling. Every
improvement factor and every log slope remains the same. This is the situation
for a runtime score whose assumed optimum is zero.

If the true optimum is a positive value `L`, the defensible residual is instead:

```text
residual = y - L
```

That is a different hypothesis, and it requires independent evidence about
`L`.

## Classification of all eight algorithm series

| Series | Native metric | Bound | Valid remaining quantity | Result |
|---|---|---|---|---|
| CIFAR-10 | Seconds to fixed 94 percent accuracy | Lower bounded, practical optimum unknown | `seconds - L` if `L` is externally justified | Current log-seconds chart is the zero-floor case. |
| nanoGPT | Minutes to fixed validation loss | Lower bounded, practical optimum unknown | `minutes - L` if `L` is externally justified | Current log-minutes chart is the zero-floor case. |
| Stockfish | Elo versus Stockfish 15 | Unbounded | Formal 100-percent-score shortfall against a specified fixed opponent | Elo pace is anchor-invariant; formal shortfall pace is opponent-specific and is not distance to optimal chess. |
| Hutter enwik9 | Archive plus compressor bytes | Lower bounded, optimal description length unknown | `bytes - optimum` if the optimum were known | Bytes are already the zero-floor remainder under constant scaling. |
| Gurobi | Cumulative speedup factor | Positive and unbounded | Relative runtime `1 / speedup` | Log speedup is negative log relative runtime. |
| CVRPLIB | Objective events and proofs over 100 instances | Proof denominator is 100; event count is not | `100 - distinct proven instances` | The valid remainder is 78 before and after the cutoff. |
| MIPLIB | Repeated solution updates | No usable denominator in aggregate data | Requires instance objectives, bounds, and status histories | Cumulative updates already exceed 100 and are not remaining error. |
| ECDSA.fail | Toffoli count times peak qubits | Positive, optimum unknown | `score - optimum` if known | Current chart already uses log score. The contest predates the thread, but this repository series was added afterward. |

The machine-readable version is
[scale-classification.csv](derived/scale-classification.csv).

## Matched six-month result at a zero floor

The primary windows are 2025-08-11 to 2026-02-11 and 2026-02-11 to
2026-08-11. Runtime and byte standings are carried to the boundaries.
Stockfish instead uses trailing 30-day daily-mean anchors.

| Series and transformed metric | Prior start | Cutoff | Post end | Prior annual factor | Post annual factor | Post/prior log pace |
|---|---:|---:|---:|---:|---:|---:|
| CIFAR-10 seconds, unacknowledged claim included | 2.590 | 1.990 | 1.828 | 1.687 | 1.187 | 0.328 |
| CIFAR-10 seconds, accepted claims only | 2.590 | 1.990 | 1.990 | 1.687 | 1.000 | 0.000 |
| nanoGPT minutes | 2.817 | 1.496 | 1.230 | 3.512 | 1.484 | 0.314 |
| Stockfish expected-score error, thread snapshot | 0.35098 | 0.33133 | 0.31337 | 1.121 | 1.119 | 0.984 |
| Stockfish expected-score error, live sensitivity | 0.35098 | 0.33133 | 0.31251 | 1.121 | 1.125 | 1.032 |
| Hutter bytes, awarded only | 110,793,128 | 110,793,128 | 110,793,128 | 1.000 | 1.000 | undefined because both paces are zero |
| Hutter bytes, author-reported pending claim included | 110,793,128 | 110,793,128 | 109,650,047 | 1.000 | 1.021 | undefined because prior pace is zero |
| Hutter bytes, committee-tested pending claim included | 110,793,128 | 110,793,128 | 109,671,639 | 1.000 | 1.021 | undefined because prior pace is zero |

These numbers support a local zero-floor slowdown for the two speedruns, stable
pace for Stockfish, and one sparse pending improvement for Hutter. They do not
support a shared causal effect.

Important status qualifications:

- CIFAR-10's 1.828-second point is unacknowledged. The accepted frontier remains
  1.99 seconds, so accepted post progress is zero.
- Both Hutter package totals are pending stage values. The awarded frontier
  remains 110,793,128 bytes, so official awarded post progress is zero.
- Gurobi has no post-cutoff release and is omitted from the numeric comparison.

Full precision is in
[matched-window-rates.csv](derived/matched-window-rates.csv).

## Unknown-floor sensitivity

For each speedrun, the floor at which prior and post log paces become equal is
very close to the latest value:

| Series | Latest value | Equal-pace floor | Remaining gap | Gap as share of latest |
|---|---:|---:|---:|---:|
| CIFAR-10 | 1.828 seconds | 1.76562 seconds | 0.06238 seconds | 3.4 percent |
| nanoGPT | 1.230 minutes | 1.16011 minutes | 0.06989 minutes | 5.7 percent |

Any floor above the threshold but below the latest record makes post-period
residual pace faster than prior pace. Any lower floor preserves the local
slowdown. A future record below an assumed floor immediately falsifies that
floor.

The thresholds are sensitivity boundaries, not physical estimates. Neither CSV
contains component timing, kernel lower bounds, fixed overhead, or a proof of
minimum achievable runtime. Short-tail nonlinear fits also produce unstable
floors when the fitting start date or weighting changes.

## How regular halving can be manufactured

Take three points in equal-length windows and choose the floor:

```text
L = (b**2 - a*c) / (2*b - a - c)
```

This makes:

```text
(a - L) / (b - L) = (b - L) / (c - L)
```

The residual therefore shrinks by the same factor in each window by
construction.

For nanoGPT, equal 166-day endpoints are 2.817, 1.535, and 1.230 minutes. The
fitted floor is 1.134785 minutes. Residuals become 1.6822, 0.4002, and 0.0952
minutes. Each falls by 4.203x, equivalent to an 80.1-day half-life.

For CIFAR-10, equal 158-day endpoints are 2.590, 1.990, and 1.828 seconds. The
fitted floor is 1.768082 seconds. Residuals become 0.8219, 0.2219, and 0.0599
seconds. Each falls by 3.704x, equivalent to an 83.6-day half-life.

These are useful demonstrations of non-identification. They are not evidence
that either true floor has that value. The same data were used both to choose
the transformation and to judge its regularity.

The calculations are in
[floor-sensitivity.csv](derived/floor-sensitivity.csv).

## nanoGPT and the denominator problem

The repository's verdict compares a 1.5x improvement in partial 2026 with a
1.9x improvement in full 2025. That compares distances, not rates.

| Period | Start | End | Days | Raw factor | Annual factor | Record rows | Annualized rows |
|---|---:|---:|---:|---:|---:|---:|---:|
| Calendar 2025, crosses timing-rule changes | 3.570 | 1.894 | 365 | 1.885 | 1.886 | 39 | 39.0 |
| Post-rule May 24 to December 31, 2025 | 3.014 | 1.894 | 221 | 1.591 | 2.155 | 35 | 57.6 |
| 2026 through July 17 | 1.894 | 1.230 | 197 | 1.540 | 2.226 | 33 | 60.9 |
| 2026 carried through August 11 | 1.894 | 1.230 | 222 | 1.540 | 2.034 | 33 | 54.0 |
| February 11 through August 11 | 1.496 | 1.230 | 181 | 1.216 | 1.484 | 17 | 34.3 |

The printed calendar arithmetic changes sign after exposure normalization, but
it crosses the leaderboard's February and May re-timings and is not a
measurement-comparable rate. The clean post-rule 2025 segment is faster than
2026 carried through the thread date, but slightly slower than 2026 stopped at
the July 17 record. The post-February result is slower still because January and
early February were unusually fast. The conclusion is sensitive to cutoff,
endpoint, and timing protocol.

Record counts are not a quality-adjusted efficiency metric, but they also do
not support the unnormalized yearly verdict. Details are in
[nanogpt-period-normalization.csv](derived/nanogpt-period-normalization.csv).

## Stockfish expected-score error

For fixed-opponent Elo `E`:

```text
p = 1 / (1 + 10 ** (-E / 400))
error = 1 - p
```

Using the thread's vendored daily means and then averaging available daily means
over the preceding 30 days gives:

| Date | Elo anchor | Expected score | Expected-score error |
|---|---:|---:|---:|
| 2025-08-11 | 106.788 | 64.902 percent | 35.098 percent |
| 2026-02-11 | 121.977 | 66.867 percent | 33.133 percent |
| 2026-08-11 | 136.270 | 68.663 percent | 31.337 percent |

The annual error-reduction factors are 1.121 before and 1.119 after. Applying
the locally preserved live-window delta through August 10 changes the final
error to 31.251 percent and the post factor to 1.125. The small sign change from
0.984 to 1.032 in the post/prior log-pace ratio shows data-version sensitivity,
not notable acceleration.

### Reference-opponent sensitivity

Changing the absolute Elo origin cannot change the result. If every rating and
the opponent rating receive the same additive constant, every rating
difference, increment, and slope is identical. Subtracting any fixed opponent
rating from the engine series also leaves its time increments unchanged.
Choosing a different opponent matters only after the nonlinear expected-score
mapping changes the estimand. For a hypothetical opponent rated `A` Elo
relative to Stockfish 15, the model-implied expected-score shortfall is:

```text
shortfall(E, A) = 1 / (1 + 10 ** ((E - A) / 400))
```

The table compares day-normalized log-shortfall paces. A post/prior ratio above
one indicates acceleration:

| Opponent offset from Stockfish 15 | Expected score at cutoff | Thread post/prior pace | Live post/prior pace |
|---:|---:|---:|---:|
| -200 Elo | 86.453 percent | 0.968 | 1.015 |
| 0 Elo, source opponent | 66.867 percent | 0.984 | 1.032 |
| +100 Elo | 53.159 percent | 0.995 | 1.044 |
| +137.815 Elo | 47.722 percent | 1.000 | 1.049 |
| +200 Elo | 38.957 percent | 1.007 | 1.057 |
| +400 Elo | 16.792 percent | 1.027 | 1.078 |

The thread snapshot crosses from deceleration to acceleration at an opponent
offset of `+137.814697688` Elo. At that point both annual shortfall-reduction
factors are `1.08430077`. The thread ratio is bounded between 0.957 and 1.041
across the full range of hypothetical target ratings under the scalar Elo
model. The live endpoint is above one across that range, from 1.003 to 1.094,
because its endpoint Elo gain per day is already 0.27 percent faster after the
cutoff. The 1.094 upper limit compares vanishingly small shortfall-reduction
paces as the modeled opponent becomes arbitrarily strong; it is not a
substantive 9.4 percent acceleration effect.

Only the zero-offset row represents games against the source's actual
Stockfish 15 opponent. Every other row changes the target opponent and
extrapolates through the Elo model. It is not a neutral rescaling of the same
observed match result. The sign flip therefore shows that expected-score
shortfall is not an anchor-independent measure of remaining chess progress. By
contrast, the endpoint Elo pace ratios are anchor-invariant: 0.957 in the
thread snapshot and 1.003 with the live endpoint. All of these values remain
close to constant pace. Machine-readable finite anchors and analytic weak- and
strong-opponent limits are in
[stockfish-anchor-sensitivity.csv](derived/stockfish-anchor-sensitivity.csv).

The transform is also not a universal chess error measure. Its shortfall is
failure to score against Stockfish 15, and it treats 100 percent expected score
as zero error without establishing that a perfect score is attainable. Forced
draws could make the attainable ceiling lower. Against the source-native
Stockfish 15 opponent, the endpoint remains far from a 100 percent expected
score, so severe probability saturation is not present in that specific
comparison.

Daily-mean trend fits point in the same direction:

| Snapshot and window | Tested dates | OLS Elo/year | Theil-Sen Elo/year |
|---|---:|---:|---:|
| Thread snapshot, prior | 35 | 42.29 | 41.07 |
| Thread snapshot, post | 35 | 33.28 | 31.65 |
| Live sensitivity, post | 39 | 32.16 | 30.80 |

The three thread anchors average only 5, 7, and 3 tested dates in their trailing
30-day windows. The live endpoint uses 7. This sparse and uneven support is why
the output reports the anchor counts explicitly.

The upstream measurement configuration changed from an unintended BMI2 build
to AVX2 on 2026-04-26, so neither slope should be interpreted as a clean
software-only rate. See [stockfish-trends.csv](derived/stockfish-trends.csv).

## Compression as remaining error

If compression performance is reported as a percentage of the one-billion-byte
corpus removed, `100 - score` is just compressed bytes as a percentage of the
corpus. The chart already plots this remaining quantity under constant
rescaling.

The true irreducible description length is unknown. Subtracting an assumed
floor near the current record can make progress appear arbitrarily fast. The
author-reported pending package moves the zero-floor Hutter total 1.032 percent
between heterogeneous local dates 661 days apart. The committee-tested build
moves it 1.012 percent and began verification one day later. There was no
movement in the matched prior window, so no pre/post pace ratio is identified.

The one-percent prize threshold also censors smaller advances and may encourage
step sizes to bunch near one percent. That is a submission-rule mechanism, not
a natural residual-halving law.

## Gurobi inverse runtime

Using the local v10 to v12 factors and correcting v13 gives 1.130, 1.086,
1.131, and 1.082. Their chained product is 1.501751708. The natural index
transform is:

```text
implied chained runtime index = 1 / chained speedup index
```

Starting from version 9.5, the implied index is:

```text
100.00, 88.50, 81.49, 72.05, 66.59 percent
```

The geometric gain is about 10.70 percent per release, which implies an index
half-life of 6.82 releases. This is not an observed common-cohort runtime ratio
because fixed suite membership, weighting, filtering, and timeout treatment are
not established. It is not regular annual halving.

No transform can create a post-period observation. The audit directly verified
only the v13 official table, so it does not chain an unsourced historical
hard-model bracket.

## The genuine 100-item denominator

CVRPLIB has a fixed cohort of 100 X instances. Its cumulative chart already
uses the valid remainder:

```text
unproven = 100 - distinct instances with an optimality proof
```

There are 22 proven and 78 unproven instances at 2025-08-11, 2026-02-11, and
2026-08-11. It is neither near zero nor halving. Objective-improvement events
are separate and can repeat on one instance, so `100 - event count` would be
invalid.

See [cvrplib-remaining.csv](derived/cvrplib-remaining.csv).

## Conclusion

The additional reply identifies a real family of concerns: mature contests can
have less opportunity left. But the thread's metrics are not being compressed
by a common 100-point ceiling. A zero-floor remaining-error transform leaves the
runtime matched-window result unchanged and leaves Stockfish essentially flat.
A post-hoc positive runtime floor can reverse the local result, but the floor is
not identified and regular halving can be made tautological.

The strongest actual scale bias is different: nanoGPT compares unequal time
exposure, sparse panels treat missing releases as flat progress, and several
event-count series ignore improvement magnitude and effort.
