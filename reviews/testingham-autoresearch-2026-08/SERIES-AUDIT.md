# Series-by-series audit

## Summary

| Panel | Data integrity | Rate conclusion after correction | Evidentiary status |
|---|---|---|---|
| CIFAR-10 | Mostly traceable but hand-assembled; final claim unacknowledged | Local slowdown on zero-floor log runtime | Low confidence |
| nanoGPT | All 89 local record rows match the upstream ledger | Post-February slowdown; normalized comparison changes with timing protocol and endpoint | Mixed and cutoff-sensitive |
| Stockfish | Core Elo values are useful; chart annotation and configuration claims need correction | Stable to slower in matched windows | Descriptive only, with no meaningful post-LLM period |
| Hutter enwik9 | Pending total loses scoring stage and disputed credit; assistance labels are incomplete | Officially flat, with one qualifying pending entry | Inconclusive |
| Gurobi | One of four values is materially mistranscribed | Four release gains have no clear trend after correcting v13 | Cannot test the claimed era |

## CIFAR-10

### Claim being evaluated

The thread says there are AI-driven contributions but no clear acceleration
relative to the historical trend.

### What the local ledger supports

The plotted A100 series falls from 18.1 seconds in December 2022 to 1.99
seconds in October 2025. The only later point is a 1.828-second claim dated
2026-07-09. It is marked unacknowledged in the repository.

Using matched windows and including that claim:

```text
2025-08-11  2.590 seconds
2026-02-11  1.990 seconds
2026-08-11  1.828 seconds
prior annual factor  1.687x
post annual factor   1.187x
post/prior log pace  0.328
```

This is a clear local slowdown on the zero-floor log-runtime measure. Excluding
the unacknowledged point leaves the accepted frontier at 1.99 seconds and gives
zero accepted post-cutoff progress.

The result is directionally consistent under calendar exposure normalization.
Calendar 2025 improved 2.59 to 1.99 seconds, about 1.302x. January 1 to July 9,
2026 improved 1.99 to 1.828 seconds, which annualizes to about 1.178x. The
evidence still consists of one later claim, so it does not identify a change in
the underlying trend.

### Remaining-error sensitivity

The log-seconds plot is already the zero-floor remaining-error plot. Matched
prior and post residual paces become equal only at a fitted floor of 1.76562
seconds, 0.06238 seconds below the latest claim. That proximity makes the
conclusion highly sensitive if such a floor is assumed, but no physical bound
in the source justifies it.

An equal-window fit can force constant halving at a floor of 1.76808 seconds.
This is an algebraic fit to the endpoints, not validation of the floor.

### Measurement and comparability issues

- The 1.828-second point is a lab report rather than an acknowledged leaderboard
  record.
- The report documents precomputed augmentation, selection of fast host
  machines, and an untimed cooldown. Some improvement is legitimate, but these
  choices change what wall time includes.
- The ledger mixes run, announcement, and report dates. Hiverge's run occurred
  in summer 2025 but is dated to its October announcement.
- A fixed A100 model does not fix provider, host CPU, driver, PyTorch version,
  compiler, thermal state, or timing harness.
- The public test target is repeatedly optimized and can reward benchmark- or
  harness-specific changes.
- The series is hand-assembled because there is no maintained dated upstream
  ledger. One historical record has only a date bracket.
- CIFAR-10 and nanoGPT share a small speedrun ecosystem, overlapping firms, GPU
  work, and techniques, so they are not independent replications.

### Attribution timing

The first acknowledged AI-labeled record is Hiverge's 2025 result, and its run
predates both January and February 2026. The proposed post period is therefore
not the onset of AI participation. The unacknowledged Fable claim represents
five large agent runs with the best result reported, but failed attempts and
total search compute are not in the ledger.

### Verdict

The panel supports a cautious descriptive statement that this tiny record
ladder did not accelerate after February on a zero-floor runtime scale. It does
not support a trend break or a causal claim about autoresearch. Confidence is
low because one disputed point determines the entire post result.

## nanoGPT

### Source accuracy

The local CSV matches the upstream modded-nanogpt table for all 89 record
numbers, dates, and times. No later accepted upstream record was found at the
audit snapshot. This is the strongest source ledger among the five panels.

### The headline denominator and protocol errors

The repository calls 1.5x progress in 2026 slower than 1.9x in 2025. The former
covers only part of a year, while the latter covers a full calendar year.

```text
calendar 2025:             3.570 to 1.894 minutes, 1.885x raw, 1.886x/year
post-rule 2025 segment:    3.014 to 1.894 minutes, 1.591x raw, 2.155x/year
2026 through July 17:      1.894 to 1.230 minutes, 1.540x raw, 2.226x/year
2026 through thread date:  1.894 to 1.230 minutes, 1.540x raw, 2.034x/year
```

The first row is arithmetic rather than a comparable performance interval. It
crosses the documented February and May re-timings. Starting at the 3.014-minute
May 24 re-timing produces the clean post-rule 2025 row. It is faster than 2026
carried through the thread date but slightly slower than 2026 ended on July 17.
Unequal exposure still biases the raw 1.5x versus 1.9x comparison, but it does
not support a robust reversal. Record cadence rises from 39 rows in calendar
2025 to an annualized 54.0 rows by the thread date, or 47.5 unique record dates
per year versus 38.0 in 2025.

### Why the matched-window answer differs

The early 2026 frontier moved unusually quickly. A February cutoff comes after
most of that burst:

```text
2025-08-11  2.817 minutes
2026-02-11  1.496 minutes
2026-08-11  1.230 minutes
prior annual factor  3.512x
post annual factor   1.484x
post/prior log pace  0.314
```

A symmetric February 1 comparison gives the same qualitative result. A direct
same-month 2025 comparison would cross the timing-rule break, so it is not a
clean comparator. The result can be described accurately only with its cutoff,
endpoint, and timing protocol.

The chart shades January 2026, the prose invokes six months from August 11, and
the page's verdict compares calendar years. Those are three different
estimands.

### Launch and maturation

nanoGPT began in May 2024 from a deliberately improvable GPT-2 reproduction.
Many standard and pending optimizations were then incorporated. Its 12.6x
launch-year improvement is not a stable historical rate. A slowdown from that
launch burst is expected even without any change in researcher quality or
tools.

Calling the contest legacy is inaccurate by age, but the additional reply's
maturation intuition applies. A young leaderboard can consume obvious
opportunities quickly.

### AI attribution

Five rows are explicitly AI-labeled. Their immediate improvements and times to
the next record are:

| Record | System | Immediate gain | Days until next record | Next label |
|---:|---|---:|---:|---|
| 32 | hiverge.ai | 1.167 percent | 4 | human |
| 60 | Locus | 0.898 percent | 2 | human |
| 69 | Aster | 0.456 percent | 1 | human |
| 72 | Station | 1.319 percent | 2 | human |
| 87 | Recursive | 0.790 percent | 32 | human |

These small immediate steps should not be compared only with exceptional
historical human steps such as Muon or U-Net. The table is descriptive and too
small and dependent to establish an AI-versus-human effect distribution.

Immediate-step accounting is not a no-AI counterfactual. A later human row may
inherit an AI change. Conversely, labels are a floor because undisclosed use is
counted as human.

AI participation also predates the proposed cutoff. The first labeled AI row
is in September 2025, followed by January 16 and February 2 and 10, 2026.

### Protocol and cost issues

- Timing rules changed after record 21. Ten warmup steps became timed and a
  compiler-tuning option was banned. The comparable retiming is 3.014 rather
  than 2.933 minutes, a 2.76 percent discontinuity.
- The leaderboard fixes timed GPU training, not total resource use. Current
  runs can have compilation overhead several times longer than the measured
  training time.
- Some records arise from PyTorch, compiler, kernel, and system changes rather
  than a clean category of algorithmic discovery.
- There is no count of entrants, attempts, tokens, GPU-hours, or discarded
  candidates.
- Record rows are cumulative and serially dependent.

### Verdict

The frontier slowed after its January burst on the zero-floor log-runtime
measure. Unequal exposure biases the repository's raw yearly comparison, but
the clean post-rule comparison changes with the 2026 endpoint. "No obvious
trend change" is therefore too unqualified. A better verdict is mixed,
protocol-sensitive, and cutoff-sensitive.

## Stockfish

### Descriptive trend

Daily means prevent dates with many tested builds from dominating. In the
matched windows:

```text
thread prior OLS slope       42.29 Elo/year
thread post OLS slope        33.28 Elo/year
thread prior Theil-Sen       41.07 Elo/year
thread post Theil-Sen        31.65 Elo/year
live post OLS slope          32.16 Elo/year
live post Theil-Sen          30.80 Elo/year
```

This supports slower recent Elo progress rather than acceleration. In the
thread snapshot, expected-score-error factors are 1.121 before and 1.119 after.
The live-window sensitivity is 1.121 before and 1.125 after, which is a tiny
sign reversal around an essentially stable pace rather than notable
acceleration.

### The scale is not bounded at 100

Elo is unbounded and already a log-odds scale. The series exceeded 100 Elo long
before the thread, so `100 - Elo` would become zero and then negative.

Converting Elo to expected score against Stockfish 15 is possible, but the
result is opponent-relative rather than distance to optimal chess. The current
anchor implies about 68.7 percent expected score, not severe saturation near
100 percent.

The choice of absolute Elo origin cannot change an Elo trend because adding a
constant to every rating leaves every difference and slope unchanged. Choosing
a different reference opponent is not an origin change: it changes the
estimand before applying the nonlinear expected-score complement. Raw Elo pace
still does not change because subtracting any fixed opponent `A` cancels from
each time difference. Let `A` be a hypothetical opponent's Elo relative to
Stockfish 15. In the thread snapshot, the post/prior
expected-score-shortfall pace ratio crosses one at `A = +137.815` Elo. It
ranges from 0.957 for an arbitrarily weak opponent to 1.041 for an arbitrarily
strong one. The live endpoint produces a ratio above one for every modeled
target rating, ranging from 1.003 to 1.094. The upper limit compares
vanishingly small shortfall-reduction paces against an arbitrarily strong
modeled opponent. Only `A = 0` corresponds to the actual source tests. The sign
flip therefore demonstrates opponent-relative metric sensitivity around an
essentially constant pace, not robust acceleration. The complement also uses
100 percent expected score as a formal bound without establishing that it is
attainable under draws and the opening protocol. Machine-readable finite-anchor
results and analytic limits are in
[stockfish-anchor-sensitivity.csv](derived/stockfish-anchor-sensitivity.csv).

### Wrong LLM marker

The credited commit is `db98633b1f8bbcad850bee892ec143ff8723ba80`.
NextChessMove reports it at 139.42 plus or minus 1.95 Elo. The chart instead
selects the last local row on that date, commit `23cf5d...`, at 137.27 plus or
minus 1.97 Elo.

The source field is `committerDate`, not test date. Same-date rows are distinct
commits, not repeated measurements of one build. Their roughly three-Elo spread
can still largely be measurement noise, but it does not identify the credited
commit and should not be described as replicate noise from one build.

The credited row's 139.42 is a nominal 0.28 Elo above the prior local maximum of
139.14 on the plotted Standard Elo series. The chart label "not an Elo record"
is false in that narrow nominal sense. The difference is statistically
meaningless relative to about 2 Elo uncertainty on each estimate. It also is
not a record on the separate Gamepair metric: 331.46 versus the prior 331.77.

The original README already says the marker is date-only and its height does
not measure the patch's effect. That is a useful caveat, but it does not fix the
wrong build identity or record label. Six local commits follow the credited row
on the same date. There is no later-date vendored interval. The live source adds
22 rows dated August 1 to 10, still too short for a meaningful post-LLM trend.

### Measurement discontinuity

NextChessMove states that it had mistakenly built for BMI2 on AMD EPYC servers
and switched to AVX2 from commit `e17725f4` on 2026-04-26. The last local value
before the change is 127.23 and the first is 132.92, a 5.69-Elo step.

This breaks a fixed compilation protocol and confounds an algorithm-only
interpretation, although the source's fixed physical-hardware statement can
remain true. Subtracting the observed step as a crude sensitivity would make
2026 progress look slower, not faster, but the adjustment is not a clean
estimate of the architecture effect because it compares two different code
commits as well as two build targets.

### Sampling and update integrity

- Testing density varies greatly across years. Raw build counts cannot be
  compared as discovery counts.
- The live page contained 2,582 rows at audit time versus 2,542 locally, plus
  historical backfills and corrections. A date-only staleness probe cannot
  detect same-date additions or changed history.
- Two local values no longer appeared in the current upstream array.
- The page offers Standard and Gamepair Elo. Only Standard is vendored.
- Measurement errors near plus or minus 2 Elo are in the CSV but absent from
  the chart.

### Verdict

The narrow slower-Elo description is robust and may be strengthened after
accounting for the architecture break. Expected-score error is essentially
stable and changes sign slightly in the live sensitivity. The chart cannot
measure a durable effect of LLM-assisted Stockfish development because the
thread snapshot has no later-date interval. Source and annotation corrections
are still material.

## Hutter enwik9 compression

### Pending result uses the wrong score

The repository uses 109,190,109 bytes for cmix-lex. That is the archive-only
value. The author's Hutter calculation is:

```text
archive9       109,190,109
compressor         459,938
Hutter total   109,650,047
```

Against the prior 110,793,128-byte record, the author's total improves by
1.0317 percent, not 1.4469 percent. It is 35,149 bytes below the maximum
qualifying integer total. The entry remained pending at the review snapshot,
so this is an author-reported pending value rather than an awarded result.

The official June 27 judging post describes a separately compiled and tested
build: a 470,599-byte compressor plus a 109,201,040-byte archive, totaling
109,671,639. Its 1.0122 percent gain also qualifies. The post initially names
shared credit with Kaido Orav, but its discussion says the allocation was
disputed and a final split remained pending. The repository's single
archive-only value and Ibrahim-only row therefore lose both stage and credit
provenance.

### Metric mixing

The Hutter metric adds the compressor to its self-extracting archive. The Large
Text Compression Benchmark uses a different archive/decompressor convention.
Both are byte-valued and can share a numerical axis, but their levels and score
definitions are not interchangeable.

Recent differences between Hutter totals and archive-only numbers equal
hundreds of kilobytes of executable size. Applying one convention to another is
large relative to the one-percent prize threshold.

### AI and model assistance

The repository's narrow statement is that no record credit names a language
model or agent. The following methods do not disprove that authorship claim,
but they do falsify any broader implication that the systems lacked model
assistance:

- fx2-cmix describes a pipeline that embeds each article with
  voyage-large-2-instruct, then applies dimensionality reduction, clustering,
  sorting, and manual adjustment.
- starlit maps articles with Doc2Vec and solves a traveling-salesman problem to
  select an article order.

These facts do not make an agent the author. They show why authorship and tool
assistance require separate fields. The model-assisted fx2 result also predates
2026 and therefore does not show recent acceleration.

### Rules, censoring, and dates

- The prize pays only for an improvement of at least one percent. Smaller gains
  are censored, and the hurdle may encourage bunching near the threshold.
- The current rules use `70,000 / T` hours and retain `50,000 / T` in an HTML
  comment. That suggests a text change, but the comment alone does not date when
  an effective rule changed.
- Execution resources for the submitted compressor are capped, but offline
  research, ordering search, model inference, cloud compute, and manual tuning
  are not.
- Dates mix submission, verification, announcement, and award. The local ledger
  uses 2024-09-03 for fx2, while its repository reports an award on 2024-10-08.
- The `cmix` and PAQ lineage dominates awarded entries, while the uncapped
  comparator consists largely of successive `nncp` releases. Events are not
  independent algorithm families.
- The local uncapped chronology omits cmix v18's 2019-08-02 record and keeps
  nncp v2's printed archive-only total despite a separately listed 99,671-byte
  decompressor. Neither issue changes the current endpoint, but both make the
  earlier level and cadence less reliable.
- The interactive chart drops the `award` field before plotting, so it connects
  the pending cmix-lex point with a solid line and filled marker. That conflicts
  with the static chart and prose, which correctly distinguish pending status.
- The staleness probe checks whether the old record text remains on a page that
  retains old records, so it can miss a new winner.

### Cadence

The heterogeneous local dates show two short 2024 intervals followed by a
return to the earlier roughly two-year cadence:

| Interval | Days | Improvement |
|---|---:|---:|
| 2019 score baseline to starlit | 697 | 1.132 percent |
| starlit to fast-cmix | 776 | 1.038 percent |
| fast-cmix to fx-cmix | 201 | 1.382 percent |
| fx-cmix to fx2-cmix | 214 | 1.586 percent |
| fx2-cmix to author-reported pending cmix-lex | 661 | 1.032 percent |

These dates mix baseline, verification, announcement, and award semantics. The
first interval also begins about seven and a half months before the expanded
prize opened, so it is not contestant exposure. The table is a local chronology
sensitivity, not a normalized event-rate estimate. It is not regular
acceleration or regular halving. Because the last point is pending and
threshold-censored, "inconclusive" is better supported than "no acceleration."
Using the committee verification date and tested total changes the final
sensitivity to 662 days and 1.012 percent, without changing that verdict.

## Gurobi

### Factual error

The archived official v13 table is:

| Algorithm | Overall, models over 1 second | Hard models over 100 seconds |
|---|---:|---:|
| LP | 0.6 percent | 3.9 percent |
| MIP | 8.2 percent | 15.9 percent |
| MIQP | 5.1 percent | 7.3 percent |
| MIQCP | 13.2 percent | 25.8 percent |

The repository assigns the LP overall result to MIP, then describes MIP's
overall result as the hard-model figure. Commit `8ddadd244a8136d7` changed the
previous 1.082 v13 factor to 1.006 and propagated the error into prose and the
image.

The local v10 to v12 factors, followed by the source-corrected v13 factor, are:

```text
v10  1.130
v11  1.086
v12  1.131
v13  1.082
```

Their product is 1.501751708, not 1.396268223. This cumulative correction is
conditional on the three earlier local factors, whose live row URLs no longer
provide stable primary evidence. The wrong v13 figure makes the final release
look nearly flat.

### No post-period observation

The final release is 2025-11-18, 85 days before the February cutoff and 44 days
before the chart's January shading. Previous release intervals were 385, 351,
and 364 days. Only 266 days had elapsed from v13 to the thread, so the observed
cadence did not yet imply a missing release.

Extending the step line horizontally into August 2026 represents the last known
state, but visually it looks like measured post-period stagnation. The correct
inferential label is no post-release observation.

### Corrected trend

Four log gains have no discernible trend. The v10 and v12 gains are larger than
v11 and v13, but four points cannot distinguish acceleration from deceleration.
The geometric speed gain is about 10.70 percent per release.

Inverse chained speedup gives an implied runtime index of 66.59 percent after
v13 and a 6.82-release half-life. It is not an observed common-cohort runtime
ratio because suite membership and aggregation continuity are not established.
The 100-point saturation concern does not apply.

### Benchmark validity

- This is a private vendor benchmark, not a public leaderboard.
- The vendor selects the suite, runs it, filters instances, and reports
  aggregates without raw runtimes or uncertainty.
- The repository does not establish fixed suite membership, weights, timeout
  treatment, or filtering across all releases.
- Thresholding on runtime can create a changing cohort as instances become
  easier; the available source does not establish the membership rule across
  releases.
- No independent Gurobi benchmark covers the recent period after its 2024
  withdrawal from the public comparison cited by the repository.
- Release gains mix algorithms, presolve, engineering, parallelism, defaults,
  compiler behavior, and numerical changes.
- No AI credit in proprietary release notes is not evidence of no AI use.
- Existing checks recompute prose from the same CSV. They pass even when the
  source value is wrong.

### Verdict

The four-release history with v13 corrected does not visibly accelerate, but
the panel is essentially unusable as evidence for a post-January or
post-February 2026 claim. It has zero post-period observations and one of four
plotted inputs is wrong.

## Related series not shown in the thread

### CVRPLIB

CVRPLIB is the only algorithm series with a genuine denominator of 100 for one
component. Twenty-two instances have optimality proofs and 78 remain unproven
at all three matched-window dates. It is not near saturation and does not
halve. Objective improvements can repeat on one instance and cannot use the
same denominator.

### MIPLIB

MIPLIB is not the mixed-integer-programming image in the X thread. It counts
solution-file announcements, not solver throughput. Its annual event totals are
highly batched and unweighted. The aggregate CSV lacks instance identities,
objective histories, lower bounds, and final optima, so it cannot be converted
to a defensible remaining-error series. Repeated updates can revisit the same
instance.

### ECDSA.fail

The ECDSA.fail contest shows very rapid agent-era absolute progress after its
May 2026 launch, but it has no pre-agent baseline and was added to the repository
after the thread. It is a useful example of launch saturation and omitted-case
sensitivity, not a valid counterexample within the thread's original data set.
