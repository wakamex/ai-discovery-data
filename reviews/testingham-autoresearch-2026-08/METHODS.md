# Methods

## Questions

The review separates four questions that the thread visually combines:

1. Are the plotted data and source attributions accurate?
2. Did the displayed public frontiers move faster after a specified cutoff?
3. Does a valid remaining-error transformation change that answer?
4. Can any descriptive change be attributed to workable autoresearch?

The first three can be investigated from the public ledgers. The fourth cannot
be identified from these data because there is no common intervention, effort
denominator, adoption measure, or untreated comparison group.

## Review snapshot

- Thread publication: 2026-08-11 23:41:50 to 23:46:36 UTC.
- Supplied terminal post: `2087324838721667219`.
- Inferred thread-time `main` head from the local DAG and later merge timing;
  no remote ref-event snapshot is preserved:
  `9faae10a38f9ae69f7a591e5d26965c5ca2d4cc9`.
- Branch commit committer-timestamped eleven seconds before the focal post but
  merged into `main` about 38 minutes later:
  `02b40ed9c804fa7351008aa27413114d66ec8d02`.
- Commit that added the five displayed algorithm charts:
  `f8bfc68b4dbba2195c10a2008bd40c2c9c664834`.
- Local audit retrieval date: 2026-08-16.
- Local fork starting commit for this audit: `2fa67db`.

The algorithm CSVs used by the five thread panels did not change between the
thread-time commit and the audited working tree. Later commits changed prose,
source interpretation, checks, and generated output. The review therefore uses
the local vendored data while separately tracing relevant source-history edits.

## Thread and reply extraction

The supplied URL points to the sixth post in the recovered ancestor chain, not
the thread root.
The maintained X helper did not recover unnumbered ancestors from that terminal
post. Each post was therefore retrieved from the structured FxTwitter endpoint,
and the `replying_to_status` relation was followed backward until the root. The
result is a continuous six-post chain by the same account.

The logged-out X reply timeline for the supplied terminal post enumerated one
direct public reply and marked both timeline ends terminated. Its structured
per-status response independently confirmed the text, author, timestamp, and
parent. The completeness statement is limited to direct, public replies visible
at retrieval time. It cannot cover deleted, private, moderated, or withheld
posts, or replies attached to other posts in the chain.

The logged-out timeline's source-order entries, direct conversation module,
reply count, null cursors, and top and bottom termination instructions are
stored in normalized form in
[X-REPLY-TIMELINE.json](sources/X-REPLY-TIMELINE.json). Raw X HTML is
byte-volatile, so the normalized artifact is the durable completeness record.

Display-normalized text, raw trailing `t.co` entities, IDs, times, media URLs,
media hashes, and provenance are in
[X-THREAD.md](sources/X-THREAD.md) and [X-REPLY.md](sources/X-REPLY.md).
The posted JPEG identities are URL-and-hash records; corresponding thread-time
PNGs remain locally recoverable from commit `9faae10`. Current worktree PNGs are
not treated as thread-time media.

## Data inputs

The reproducible analysis reads these local files:

| Series | Local input |
|---|---|
| CIFAR-10 | `problems/algorithms-cifar10/cifar-speedrun-records.csv` |
| nanoGPT | `problems/algorithms-nanogpt/nanogpt-records.csv` |
| Stockfish | `problems/algorithms-stockfish/stockfish-ncm-elo.csv` |
| Stockfish live-window sensitivity | `reviews/testingham-autoresearch-2026-08/sources/STOCKFISH-LIVE-WINDOW-DELTA.csv` |
| Hutter enwik9 | `problems/algorithms-enwik9/enwik9-records.csv` |
| Gurobi | `problems/algorithms-gurobi/gurobi-milp-speedups.csv` |
| CVRPLIB | `problems/algorithms-cvrplib/cvrplib-x-frontier.csv` |

MIPLIB and ECDSA.fail are classified in the scale audit but are not treated as
thread evidence. The X image uses Gurobi, not MIPLIB, and the ECDSA.fail series
was added to this repository after the thread, although the contest itself
opened before the thread.

## Explicit source corrections

The analysis does not silently repair local source data. It declares three
stage-labeled constants and carries them only into derived audit outputs:

```text
Gurobi v13 overall MIP speedup = 1.082
cmix-lex author-reported pending Hutter total = 109,650,047 bytes
cmix-lex committee-tested pending Hutter total = 109,671,639 bytes
```

The Gurobi figure comes from the archived official v13 table. The cmix-lex
author total is its stated archive plus compressor. The committee total comes
from the official judging post and uses a separately compiled and tested build.
Source URLs, hashes where stable, and compact checks are in
[PRIMARY-EVIDENCE.md](sources/PRIMARY-EVIDENCE.md).

## Primary cutoff and windows

The thread says six months of workable autoresearch. The primary matched-window
analysis therefore uses:

```text
prior start  2025-08-11
cutoff       2026-02-11
post end     2026-08-11
prior days   184
post days    181
```

For a standing record, the last observation on or before a boundary is carried
forward. Carrying a record is a state definition, not a claim that a new
measurement occurred at the boundary.

The figures shade January 2026, while the literal six-month statement implies
February 11. Both choices are reported where they change the result. No cutoff
is treated as a natural experimental intervention.

## Annualization

For lower-is-better values `a` and `b` separated by `d` days, the annualized
improvement factor is:

```text
annual factor = (a / b) ** (365.2425 / d)
```

The corresponding continuous log-improvement pace is:

```text
pace = ln(a / b) * 365.2425 / d
```

Raw factors from a full year and a partial year are not comparable as rates.
Annualization assumes the observed log pace would continue, so it is a scale
normalization rather than a forecast.

Performance pace uses elapsed time between standing-value boundaries. Event
cadence uses inclusive calendar exposure because a record can occur on either
endpoint date. The derived nanoGPT table reports both denominators instead of
silently mixing them. Its full-2025 arithmetic row is also labeled
non-comparable because it crosses documented timing-rule remeasurements.

## Remaining-error transformation

For a lower-is-better metric `y` with known optimum or floor `L`:

```text
residual = y - L
pace = ln((y_start - L) / (y_end - L)) * 365.2425 / elapsed_days
half-life years = ln(2) / pace
```

The transformation is meaningful only if `L` has an external interpretation.
With `L = 0`, it reduces to the log-runtime and log-byte transformations already
used by the repository.

For adjacent windows with endpoints `a`, `b`, and `c`, the script solves for
the floor that makes prior and post log paces equal. This is a sensitivity
threshold, not an estimate. For exactly equal windows, the floor that forces
identical residual factors is:

```text
L = (b**2 - a*c) / (2*b - a - c)
```

Because the same three endpoints determine `L`, regular halving under that fit
is algebraic by construction.

## Stockfish treatment

The source has many builds on the same committer date. Treating each row as an
independent time observation would overweight high-testing dates. The audit
therefore:

1. averages Elo within each date;
2. fits ordinary least squares and Theil-Sen slopes to those daily means; and
3. uses the mean of available daily means in the preceding 30 calendar days for
   endpoint transformations.

Elo is converted to expected score against the fixed Stockfish 15 opponent by:

```text
p = 1 / (1 + 10 ** (-Elo / 400))
error = 1 - p
```

The opponent-anchor sensitivity replaces `Elo` with `Elo - A`, where `A` is a
hypothetical opponent's Elo offset from Stockfish 15. It compares annualized
log-shortfall paces at declared offsets and solves for the thread snapshot's
break-even offset. Adding the same constant to both the engine and opponent Elo
has no effect; changing `A` instead changes the opponent and the estimand. The
zero-offset result is the only row tied directly to the source matches.

This formal shortfall is failure to score against one arbitrary opponent. It
is not distance to optimal chess, its level changes if the opponent changes,
and the formal 100 percent score bound is not established as attainable.

The thread chart used the 2,542-row vendored snapshot ending July 26. A separate
live sensitivity applies the locally preserved row delta affecting the matched
window and reports the upstream array's 2,582-row scope through August 10. It
does not silently replace the thread-time data. The 30-day anchor support counts
are emitted because the three thread anchors contain only 5, 7, and 3 tested
dates.

## nanoGPT record counts and AI steps

Record rows and unique record dates are both counted because several accepted
records share a date. Counts are annualized only as a sensitivity diagnostic.
They are not Poisson events and are not weighted by magnitude, compute, or
novelty.

For each AI-labeled row, immediate improvement is computed against the prior
record and time to displacement against the next accepted row. This is not a
no-AI counterfactual. Later human-labeled rows may inherit AI-authored changes,
and deleting AI rows would erase that dependency.

## Statistical status

Every calculation in this review is exploratory. No model, cutoff, panel set,
or effect threshold was preregistered. The matched windows and alternative
cutoffs are sensitivity analyses, not promotion evidence for a causal claim.
No p-value is used to convert these dependent record ladders into a causal
result.

The absence of a visible change is not evidence of a precise zero effect. It
can mean low power, sparse publication, lack of adoption, absent attribution,
or no observation opportunity.

## Reproducibility

Generate derived files:

```sh
uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py
```

Verify committed derived files byte for byte:

```sh
uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py --check
```

The script uses only the Python standard library and local CSVs. It writes:

- `matched-window-rates.csv`
- `floor-sensitivity.csv`
- `nanogpt-period-normalization.csv`
- `stockfish-trends.csv`
- `stockfish-anchor-sensitivity.csv`
- `source-corrections.csv`
- `nanogpt-ai-steps.csv`
- `scale-classification.csv`
- `cvrplib-remaining.csv`

The external source checks are deliberately separate because live pages can
change. Their retrieval dates and hashes are preserved in the evidence note.

## Token accounting

At the review's first `task_complete` event on 2026-08-16 at 15:54:21 UTC,
[clanker-analytics v0.4.0](https://github.com/wakamex/clanker-analytics/tree/05503bbf59cd9882173ba5e35eab4cace4483854)
counted every Codex row attributed to `/code/ai-discovery-data`. This covers the
one interactive review session and its 11 subagent sessions through completion
of the research, analysis, documentation, checks, and atomic commits. It
excludes the later pull-request publication and token-accounting work.

The research snapshot contained 1,050 model turns, 120,005,002 total processed
tokens, 115,819,776 cache-read tokens, and 555,439 output tokens. Following
clanker-analytics' `billable` definition, this review used 15,767,204 effective
tokens after rounding to the nearest token:

```text
effective tokens = total tokens - 0.9 * cache-read tokens
                 = 120,005,002 - 0.9 * 115,819,776
                 = 15,767,203.6
```

As a publication-overhead sensitivity, extending the same project-level count
through creation and verification of the pull request gives 1,056 turns,
120,905,888 processed tokens, 116,694,784 cache-read tokens, 558,666 output
tokens, and 15,880,582.4 effective tokens. Both fixed cutoffs exclude the later
accounting work, preventing that work from recursively increasing the quantity
it is trying to report. The unrounded values and component counts are retained
so the boundaries, rounding, and cache discount remain explicit.

## Rating method

The 48-point rating is an explicit rubric, not a statistical estimate. Five
components receive up to 20 points each: claim calibration, source fidelity,
scale and rate treatment, timing and identification, and representativeness.
The rubric is printed in [README.md](README.md), allowing a reader to disagree
with component weights without changing the factual audit.
