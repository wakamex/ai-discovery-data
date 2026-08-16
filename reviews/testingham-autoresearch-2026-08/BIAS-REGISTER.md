# Bias register

## How to read this register

The direction column describes how a bias tends to affect the thread's
conclusion of no notable acceleration. "Toward" means it can make acceleration
look smaller. "Away" means it can make acceleration look larger. "Ambiguous"
means the sign depends on choices or unobserved facts.

Severity describes impact on this review, not a universal property of the
benchmark.

| ID | Bias | Direction | Severity | Most affected panels |
|---|---|---|---|---|
| B01 | Mature public-frontier selection | Toward | High | All |
| B02 | Public and measurable work only | Ambiguous, usually toward | High | All |
| B03 | No common intervention date | Ambiguous | Critical | All |
| B04 | AI activity contaminates the pre-period | Toward | High | CIFAR-10, nanoGPT |
| B05 | Missing observations drawn as flat progress | Toward | Critical | Gurobi, Hutter |
| B06 | Unequal period exposure | Toward | Critical | nanoGPT, partial-year verdicts |
| B07 | Cutoff after an exceptional burst | Toward | High | nanoGPT |
| B08 | Launch and frontier-maturation effects | Ambiguous | High | nanoGPT, CIFAR-10 |
| B09 | Unknown practical floors and post-hoc transforms | Ambiguous | Medium | CIFAR-10, nanoGPT, Hutter |
| B10 | Record and award threshold censoring | Ambiguous, usually toward | High | Hutter, speedruns |
| B11 | No effort, attempt, or compute denominator | Ambiguous | Critical | All |
| B12 | Incomplete and inconsistent AI attribution | Toward | High | Stockfish, Hutter, Gurobi |
| B13 | Serial dependence and inherited changes | Ambiguous | High | nanoGPT, CIFAR-10 |
| B14 | Rule, hardware, and harness drift | Ambiguous | High | nanoGPT, CIFAR-10, Stockfish, Hutter |
| B15 | Manual transcription and shared-source checks | Ambiguous | Critical | Gurobi, Hutter |
| B16 | Event counts ignore magnitude and difficulty | Ambiguous | High | CVRPLIB, MIPLIB, record cadence |
| B17 | Vendor benchmark and endogenous cohort selection | Ambiguous | High | Gurobi |
| B18 | Publication, award, and announcement date mixing | Ambiguous | High | Hutter, CIFAR-10, MIPLIB |
| B19 | No uncertainty model or predeclared change test | Ambiguous | Critical | All |
| B20 | Visual era shading and axis choices | Toward | Medium to high | Gurobi, Hutter, all figures |
| B21 | Non-independent benchmark cases | Ambiguous | Medium | CIFAR-10 and nanoGPT, compression lineages |
| B22 | Construct validity and external generalization | Ambiguous | Critical | All |
| B23 | Latest claims have asymmetric verification | Away or ambiguous | Medium | CIFAR-10, Hutter |
| B24 | Baseline and endpoint flexibility | Ambiguous | High | nanoGPT, Stockfish, MIPLIB |

## B01. Mature public-frontier selection

Mechanism:

Long, clean time series are easiest to build for old, stable, frequently cited
benchmarks. Those same qualities often mean that obvious opportunities have
already been consumed. Selecting for source stability can therefore select for
frontiers with low remaining opportunity.

Evidence here:

- CIFAR-10 is a small 2009 image benchmark, though the fixed-hardware speedrun
  lineage is newer.
- Stockfish is a decades-old engine project tested against a fixed older
  opponent.
- enwik9 is a frozen 2006 corpus under a thresholded prize.
- Gurobi is an established commercial solver release series.
- nanoGPT is young, but it began from a deliberately improvable baseline and
  rapidly matured.

Likely effect:

This selection tends to favor the no-acceleration conclusion. It is the sound
part of the additional reply's "legacy contests" objection. The exact term is
too broad because nanoGPT launched in 2024 and Gurobi is an ongoing product,
but maturity and remaining opportunity matter more than calendar age.

Correction:

Declare the sampling frame before examining outcomes. Include young and mature
tasks, tasks with different adoption rates, and fixed low-exposure controls.
Report results by task age and pre-period pace rather than treating five panels
as interchangeable.

## B02. Public and measurable work only

Mechanism:

The thread explicitly limits itself to public leaderboards. Private laboratory
efficiency improvements, internal failures, proprietary code, results without
a leaderboard, and results published after a lag are absent.

Evidence here:

The repository itself cites private-lab training-efficiency estimates and
off-leaderboard autoresearch examples, but the thread panels do not integrate
them. Gurobi is proprietary and reports only a release aggregate. Public
credits also omit unreported model use.

Likely effect:

If frontier labs adopt agents earlier than public competitions, the bias is
toward finding no acceleration. If public leaderboards disproportionately
attract AI demonstrations, the sign could reverse. There is no visibility
denominator to measure either direction.

Correction:

Keep the conclusion explicitly about observed public frontiers. Add a source
registry for private reports with separate evidentiary grades. Do not convert
absence from public credits into absence of use.

## B03. No common intervention date

Mechanism:

A before-and-after design requires a meaningful time at which treatment or
exposure changes. "Six months of workable autoresearch" is not a shared event
across these communities.

Evidence here:

- nanoGPT has AI-labeled records in September 2025, January 2026, and early
  February 2026.
- Hiverge's CIFAR run occurred in summer 2025.
- Stockfish's first explicit LLM-credited master commit is July 26, 2026.
- Hutter has model-assisted work by 2021 and 2024 but no 2026 agent-authored
  record.
- Gurobi reports no AI exposure and has no post-cutoff release.

Likely effect:

The sign is not identified. A February line assigns treated activity to the
pre-period in some panels and creates a post-period with no exposure in others.
The resulting average is not an intervention effect.

Correction:

Define exposure per series: first credible adoption, fraction of submissions
using agents, or amount of agent search. Use staggered adoption methods only
when exposure and comparison assumptions are actually observed.

## B04. AI activity contaminates the pre-period

Mechanism:

If AI-assisted progress occurs before the chosen boundary, it raises the
pre-period pace and makes the later period look slower even if the tool caused
the early burst.

Evidence here:

nanoGPT's pre-window includes explicit AI records from hiverge.ai, Locus,
Aster, and Station. The CIFAR pre-window includes Hiverge's acknowledged record.

Likely effect:

This pushes the post/pre comparison toward no acceleration. It is particularly
important for nanoGPT because the January and early-February burst drives most
of the matched-window contrast.

Correction:

Do not label calendar time as treatment when exposure is already present.
Analyze contribution-level adoption or shift the question from treatment effect
to total frontier pace with no causal language.

## B05. Missing observations drawn as flat progress

Mechanism:

A step function carries the last known state forward. That is valid for the
state of a record, but a viewer can interpret the horizontal segment as repeated
measurements showing no progress.

Evidence here:

Gurobi's last release is 2025-11-18 and its usual cadence is annual. The thread
arrives only 266 days later, before the next release would normally be expected.
There are zero post-cutoff releases. Hutter has only one pending post point and
no new award.

Likely effect:

This strongly favors a visual no-acceleration impression. For Gurobi it changes
"not yet observed" into what looks like six months of flat observed performance.

Correction:

Stop the observed line at the last observation or use a lighter carry-forward
segment. Mark the next expected observation window and label post-period sample
size. Report "no post observation" rather than a zero change.

## B06. Unequal period exposure

Mechanism:

An improvement factor accumulates with time. Comparing a partial-year factor
with a full-year factor penalizes the shorter period even under an identical
continuous rate.

Evidence here:

nanoGPT improves 1.540x through July 17, 2026 versus 1.885x in full 2025. The
repository reads 1.540 as slower. Annualization gives about 2.226x per year
through July and 2.034x when the result is carried to the thread date, both
above the printed 2025 arithmetic of 1.886x. But that 2025 interval crosses a
documented timing-rule change. The clean May 24 to December 31 segment is
2.155x per year, between the two 2026 endpoint choices.

Likely effect:

This directly biases the raw yearly evidence toward no acceleration, but a
valid normalized conclusion also depends on timing protocol and endpoint.

Correction:

Compare equal exposure and annualized log rates within one timing protocol.
Always report elapsed days and whether inactivity after the last record is
carried forward. Same calendar months are not comparable if a rule break falls
inside only one window.

## B07. Cutoff after an exceptional burst

Mechanism:

Choosing a breakpoint after a rapid run mechanically places the burst in the
baseline and makes the next period look slower.

Evidence here:

nanoGPT reaches 1.894 minutes at year-end 2025 and 1.496 by February 10, 2026.
The post-February window then reaches 1.230. The local post period is slower
than the immediately preceding window. A same-month 2025 comparison crosses the
timing-rule break and cannot resolve the difference cleanly.

Likely effect:

The February cutoff favors the no-acceleration finding. The chart's January
shading, the thread's six-month wording, and the page's yearly factors each
select a different boundary and yield different answers.

Correction:

Predeclare the breakpoint or publish a cutoff-sensitivity curve. Report how the
effect changes from January 1 through February 11 rather than choosing one
after viewing the burst.

## B08. Launch and frontier-maturation effects

Mechanism:

New contests often start from a weak baseline and collect obvious improvements
quickly. Later slowdown can reflect depletion of low-hanging fruit rather than
changes in discovery technology.

Evidence here:

nanoGPT falls 12.6x in its launch year, then much more slowly. CIFAR's public
speedrun series also begins after hardware and task conventions have already
been established. ECDSA.fail, added after the thread, shows an extreme launch
burst and sharp short-run slowing within weeks.

Likely effect:

If launch pace is treated as a stable historical trend, later periods look
artificially disappointing. If only the late mature tail is selected, a new
tool's genuine contribution may be hidden.

Correction:

Model task age and opportunity explicitly. Compare contests at similar ages or
use within-task deviations from an externally estimated maturation curve.

## B09. Unknown practical floors and post-hoc transforms

Mechanism:

For lower-is-better metrics, log `y - L` accelerates sharply as `y` approaches
an assumed floor `L`. If `L` is chosen after viewing endpoints, the analyst can
obtain almost any pace.

Evidence here:

Matched-window conclusions reverse at floors of 1.76562 seconds for CIFAR and
1.16011 minutes for nanoGPT. Equal-window formulas fit floors that force
constant 80 to 84-day halvings. Short-tail nonlinear fits are unstable to start
date and weighting.

Likely effect:

The sign is analyst-controlled. Zero-floor plots may understate progress if a
real positive floor is known, while an unsupported near-record floor can
manufacture acceleration.

Correction:

Derive floors from component profiles, physics, or independent held-out data.
Publish sensitivity over all valid floors and label fitted floors exploratory.
Do not choose a floor to make halving regular and then treat regularity as
validation.

## B10. Record and award threshold censoring

Mechanism:

Record ledgers show only successful frontier improvements. Award rules can add
an explicit minimum step. Smaller gains, failed ideas, and valuable
sub-frontier changes disappear.

Evidence here:

Hutter requires at least a one-percent improvement, making observed 1.0 to 1.6
percent steps partly a rule artifact. Speedrun ledgers show only accepted
records. Stockfish is less affected because many tested builds are retained,
but only merged or selected commits reach that testing stream.

Likely effect:

Thresholding can make the frontier look flat while sub-threshold progress
accumulates, then create sudden jumps. It can also exaggerate typical step size
by excluding small changes.

Correction:

Collect submissions and attempts where possible. For thresholded awards,
model interval-censored progress and report the rule next to cadence results.

## B11. No effort, attempt, or compute denominator

Mechanism:

Frontier pace equals opportunity, algorithm quality, participation, search
budget, compute, acceptance, and publication. The charts observe only the final
record state.

Evidence here:

No panel records agent tokens, candidate programs, human hours, GPU-hours,
failed runs, entrants, or private attempts. Fable reports several very large
agent runs but only the best frontier claim appears. Hutter permits unlimited
offline search outside the submitted resource cap.

Likely effect:

The sign is unknown. Better agents can be offset by less attention, or a burst
of attention can mimic better agents. A flat frontier does not distinguish no
effort from ineffective effort.

Correction:

Measure attempts, compute, and participant exposure. Report progress per unit
effort alongside calendar-time frontier pace. Treat calendar pace as an
ecosystem output, not pure algorithmic productivity.

## B12. Incomplete and inconsistent AI attribution

Mechanism:

Credits usually identify authors, not every tool used. Different panels label
companies, agents, commit-message acknowledgments, model-assisted pipelines, or
nothing at all.

Evidence here:

- fx2-cmix used voyage-large-2-instruct embeddings but is described as having
  no model credit.
- starlit used Doc2Vec and a TSP optimization.
- Stockfish searches one explicit commit message and misses undisclosed use.
- Gurobi's proprietary release notes disclose no contributor tools.
- nanoGPT labels named AI companies but not ordinary entrants' tool use.

Likely effect:

This usually understates AI exposure and biases against detecting its effect.
It can also overstate autonomy when a company label hides substantial human
selection and integration.

Correction:

Separate human authorship, generative-model assistance, autonomous search,
human selection, and inherited AI changes. Record evidence and uncertainty for
each field.

## B13. Serial dependence and inherited changes

Mechanism:

Record ladders are cumulative. A later entrant often starts from the previous
record and inherits its code. Rows are not independent discoveries.

Evidence here:

Every AI-labeled nanoGPT row is soon surpassed by a human-labeled row, but that
does not erase the AI change. Compression submissions largely descend from
cmix or PAQ lineages. Stockfish builds are adjacent commits in one repository.

Likely effect:

Counting immediate AI steps can understate long-run contribution if descendants
inherit them. Treating every descendant as a fresh independent event can
overstate sample size.

Correction:

Track code lineage and inherited changes. Use contribution graphs or ablations
rather than deleting labeled rows. Cluster uncertainty by lineage.

## B14. Rule, hardware, and harness drift

Mechanism:

If measurement conditions change, apparent progress or stagnation can reflect
the protocol rather than the algorithm.

Evidence here:

- nanoGPT changed timing rules after record 21.
- Stockfish switched from an unintended BMI2 build target to AVX2 in April
  2026, with an immediate 5.69-Elo jump between adjacent local values.
- CIFAR spans hosts, software stacks, and timing choices despite a fixed GPU
  model.
- The Hutter time allowance relaxed by 40 percent in its formula.
- Fable documents choices around precomputation, host filtering, and cooldown.

Likely effect:

Direction depends on the change. The Stockfish break makes recent progress look
larger; stricter nanoGPT timing made some later records look slower; relaxed
Hutter rules admit systems that would have failed the old limit.

Correction:

Version protocols, split series at breaks, rerun historical systems under the
new protocol, and show bridge measurements. Do not call the setup fixed without
checking effective loaded configuration.

## B15. Manual transcription and shared-source checks

Mechanism:

Hand-entered values can be assigned to the wrong category. Checks that derive
prose from the same CSV verify internal consistency, not correspondence with the
primary source.

Evidence here:

Gurobi's LP 0.6 percent was assigned to MIP. Hutter's archive-only value was
used as a Hutter total, and the row loses the distinct author and committee
build stages plus disputed credit. Repository checks pass the numeric errors
because the chart, README, and check share the same input.

Likely effect:

Direction is accidental. The Gurobi error makes recent progress look smaller
and favors no acceleration. The Hutter archive-only error makes the pending
gain look larger and pushes the other way.

Correction:

Vendor archive URLs, captures, hashes, table coordinates, and source excerpts.
Add source-content assertions or independent double entry. Make checks fail
when source categories change, not only when prose differs from the CSV.

## B16. Event counts ignore magnitude and difficulty

Mechanism:

Counting every update equally treats a tiny numerical change as equivalent to a
major new solution or proof.

Evidence here:

CVRPLIB objective events can revisit instances and combine incomparable
objective scales. MIPLIB's local aggregate counts repeated solution updates but
lacks the instance-level objectives and bounds needed to turn the aggregate
into remaining error. nanoGPT record count likewise ignores whether an entry
saves 0.5 percent or 20 percent.

Likely effect:

The sign depends on the distribution. High recent counts of tiny changes can
fake acceleration, while few major changes can look slow.

Correction:

Use magnitude where it is comparable, keep proofs distinct, and report count
and weighted progress together. Avoid cross-instance objective ratios unless
scaling and bounds make them meaningful.

## B17. Vendor benchmark and endogenous cohort selection

Mechanism:

Gurobi selects and runs its own private benchmark. Runtime thresholds and
timeouts can change which instances contribute to an aggregate as the solver
improves.

Evidence here:

Raw runtimes, instance weights, suite membership by release, filtering, and
uncertainty are unavailable. Overall and hard-model brackets use runtime-based
selection, and no independent recent benchmark is available.

Likely effect:

The sign cannot be determined from aggregates. Filtering easier or harder cases
can change the geometric mean independently of a common-cohort speedup.

Correction:

Publish a frozen instance cohort, raw censored runtimes, PAR rules, weights, and
hardware details. Report common-cohort sensitivity and independent reruns.

## B18. Publication, award, and announcement date mixing

Mechanism:

The observed date may be discovery, submission, merge, acceptance, batch
release, announcement, verification start, or award. Calendar bins can move
work across a cutoff without any change in when it was done.

Evidence here:

Hiverge's CIFAR work ran in summer but is dated to October. The fx2-cmix local
date is September 3, while the project reports an October 8 award.
MIPLIB batches many solution updates into one release date. Stockfish exposes
committer dates, not test timestamps.

Likely effect:

Direction depends on delays and bins. Near a six-month cutoff, even ordinary
publication lag can swap pre and post labels.

Correction:

Store all available dates with clear semantics. Use discovery or submission
date for activity when defensible, publication date for observability, and test
both when conclusions differ.

## B19. No uncertainty model or predeclared change test

Mechanism:

Visual inspection after selecting panels, cutoffs, scales, and baselines allows
ordinary noise and burstiness to be interpreted flexibly. "Notable" has no
numeric threshold.

Evidence here:

Five heterogeneous plots receive no common changepoint model. CIFAR has one
post claim, Gurobi zero releases, Hutter one pending point, and Stockfish has
measurement errors omitted from the image. nanoGPT conclusions flip with
window choice.

Likely effect:

The sign is analyst-dependent. Low power can be mistaken for evidence of no
change, while searching many panels can also produce spurious changes.

Correction:

Predeclare the panel set, cutoff, effect size, and model. Show confidence or
identified uncertainty, perform negative controls, and state when the result is
inconclusive rather than zero.

## B20. Visual era shading and axis choices

Mechanism:

Shading, extrapolated steps, axis ranges, and marker placement guide causal and
scale interpretation even when the underlying values are unchanged.

Evidence here:

- Every chart shades January 2026, while six months from the thread implies
  February 11.
- Gurobi's last value extends through the shaded area with no release.
- Hutter auto-ranges roughly 107 to 117 MB, so a five-percent total change
  occupies much of the vertical range.
- The interactive Hutter chart drops award status and renders the pending point
  filled and connected, unlike the static chart and prose.
- Stockfish marks the wrong build at the LLM date and omits error bars.
- The runtime charts appropriately use logs, but their shaded period still
  invites a visual breakpoint claim without a test.

Likely effect:

Here the common shading and carried-forward lines tend to strengthen the
impression of a shared era and post-era stagnation.

Correction:

Align shading to a declared cutoff, stop or lighten unobserved intervals, show
observation counts, include uncertainty, and add normalized rate panels only
when the transformation is justified.

## B21. Non-independent benchmark cases

Mechanism:

Several panels can share contributors, code, techniques, or lineage. Treating
them as independent confirmations overstates evidence.

Evidence here:

CIFAR-10 and nanoGPT share Keller Jordan's speedrun ecosystem, GPU kernels, and
some AI firms. Hutter winners descend largely from cmix and PAQ. Stockfish rows
are one code lineage. Gurobi releases are one vendor process.

Likely effect:

Direction is not fixed, but confidence is overstated if five panels are read as
five independent samples.

Correction:

Cluster by ecosystem and lineage. Seek replication across genuinely different
tasks, institutions, measurement protocols, and opportunity structures.

## B22. Construct validity and external generalization

Mechanism:

Each metric captures one benchmark-specific outcome. "Algorithmic efficiency"
is broader than seconds on one GPU, Elo against one opponent, bytes on one
corpus, or a vendor aggregate.

Evidence here:

Runtime improvements mix algorithms, kernels, compilers, and systems work.
CIFAR and nanoGPT repeatedly optimize fixed public targets. Hutter rewards a
specific corpus and resource envelope. Stockfish Elo does not measure general
search progress. Gurobi's suite and aggregate are private.

Likely effect:

The sign is unknown, but the general claim is much less supported than each
local descriptive claim.

Correction:

Define the construct and expected transfer before selecting metrics. Use
multiple held-out tasks, real workloads, hardware-normalized compute, and
out-of-distribution evaluation.

## B23. Latest claims have asymmetric verification

Mechanism:

Recent results are more likely to be pending or unacknowledged. Including them
can give the post period provisional gains that earlier periods receive only
after acceptance.

Evidence here:

CIFAR's sole post point is unacknowledged. cmix-lex is pending and has multiple
reported totals during judging. Earlier plotted Hutter points are awarded.

Likely effect:

Including recent claims can bias away from no acceleration by crediting
unverified gains. Excluding all pending work can bias toward no acceleration
because recent work has had less time to clear review.

Correction:

Show accepted and provisional series separately. Freeze status by equal lag
from observation date where possible.

## B24. Baseline and endpoint flexibility

Mechanism:

Bursty series can look faster or slower depending on where windows begin, which
historical years are averaged, and whether idle time after the last observation
is included.

Evidence here:

- nanoGPT's January-to-thread arithmetic looks faster than the printed full-2025
  rate, but the latter crosses a timing change. The clean post-rule result changes
  sign depending on whether 2026 ends at the last record or thread date, and it
  is much slower than the immediately preceding 184 days.
- Stockfish's year-end and local-regression slopes vary with build selection and
  a 2026 configuration break. Its raw Elo pace is invariant to a fixed
  opponent offset, but its acceleration/deceleration classification under
  nonlinear expected-score shortfall changes when a different modeled opponent
  changes the estimand.
- Hutter's one pending point is either zero official movement or positive
  provisional movement.

Likely effect:

The direction is fully choice-dependent unless the estimand is declared in
advance.

Correction:

Publish a baseline grid, endpoint sensitivity, and carried-forward versus
observed-end rates. Separate primary from exploratory windows before drawing a
verdict.

## Net assessment of the additional reply

The reply says the thread pulls legacy contests that are saturated and closer
to saturation. Its strongest point is sample selection: stable public
leaderboards tend to be mature and can have depleted easy opportunities. Its
weakest point is the implied common numeric ceiling. None of the five displayed
metrics is a native bounded 100-point score, and nanoGPT is young.

The appropriate conclusion is not that the reply is wrong, but that it combines
three distinct mechanisms:

1. mature-task selection, which is important here;
2. true approach to a performance floor, which is plausible but unidentified;
3. bounded-score compression, which does not describe the displayed native
   metrics.

The Stockfish sentence in the reply supplies no source and is not used as
evidence.
