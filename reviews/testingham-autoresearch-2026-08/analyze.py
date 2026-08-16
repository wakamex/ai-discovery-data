#!/usr/bin/env python3
"""Reproduce the numerical checks used in the testingham thread review.

The script reads only the repository's vendored CSVs. Two primary-source
corrections are explicit constants rather than silent edits to those CSVs:
Gurobi v13 overall MIP speedup and the cmix-lex Hutter total.

Run:
    uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py
    uv run --no-project python reviews/testingham-autoresearch-2026-08/analyze.py --check
"""

from __future__ import annotations

import argparse
import csv
import io
import math
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DERIVED = HERE / "derived"
YEAR_DAYS = 365.2425

START = date(2025, 8, 11)
CUTOFF = date(2026, 2, 11)
END = date(2026, 8, 11)

GUROBI_V13_CORRECTED = 1.082
CMIX_LEX_AUTHOR_HUTTER_TOTAL = 109_650_047
CMIX_LEX_COMMITTEE_HUTTER_TOTAL = 109_671_639


def load_csv(relative: str) -> list[dict[str, str]]:
    with (ROOT / relative).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def parsed(value: str) -> date:
    return date.fromisoformat(value)


def standing_value(
    rows: list[dict[str, str]],
    boundary: date,
    value_key: str,
    *,
    date_key: str = "date",
    predicate=lambda row: True,
) -> float:
    eligible = [
        row for row in rows if predicate(row) and parsed(row[date_key]) <= boundary
    ]
    if not eligible:
        raise ValueError(f"no value on or before {boundary}")
    eligible.sort(key=lambda row: parsed(row[date_key]))
    return float(eligible[-1][value_key])


def annual_factor(start: float, end: float, days: int) -> float:
    """Annualized improvement factor for a lower-is-better quantity."""
    return (start / end) ** (YEAR_DAYS / days)


def lower_pace(start: float, end: float, floor: float, days: int) -> float:
    """Annual log improvement rate above an assumed lower floor."""
    if not floor < end <= start:
        raise ValueError((start, end, floor))
    return math.log((start - floor) / (end - floor)) * YEAR_DAYS / days


def factor_from_pace(pace: float) -> float:
    return math.exp(pace)


def half_life_from_pace(pace: float) -> float | None:
    return math.log(2) / pace if pace > 0 else None


def expected_score(elo: float) -> float:
    return 1 / (1 + 10 ** (-elo / 400))


def softplus(value: float) -> float:
    """Return log(1 + exp(value)) without avoidable overflow."""
    if value > 0:
        return value + math.log1p(math.exp(-value))
    return math.log1p(math.exp(value))


def stockfish_expected_score_shortfall_log_reduction(
    start_elo: float, end_elo: float, opponent_elo: float
) -> float:
    """Log reduction in fixed-opponent expected-score shortfall.

    With k = log(10) / 400 and engine-opponent Elo gap d, expected-score
    shortfall is 1 / (1 + exp(k * d)). Computing the log reduction as a
    difference of softplus values remains stable for extreme opponents.
    """
    scale = math.log(10) / 400
    return softplus(scale * (end_elo - opponent_elo)) - softplus(
        scale * (start_elo - opponent_elo)
    )


def stockfish_shortfall_pace_ratio(
    elos: list[float], opponent_elo: float, pre_days: int, post_days: int
) -> float:
    pre = stockfish_expected_score_shortfall_log_reduction(
        elos[0], elos[1], opponent_elo
    )
    post = stockfish_expected_score_shortfall_log_reduction(
        elos[1], elos[2], opponent_elo
    )
    return (post / post_days) / (pre / pre_days)


def stockfish_break_even_opponent(
    elos: list[float], pre_days: int, post_days: int
) -> float:
    """Find the opponent where adjacent expected-score shortfall paces match."""

    def difference(opponent_elo: float) -> float:
        pre = stockfish_expected_score_shortfall_log_reduction(
            elos[0], elos[1], opponent_elo
        ) / pre_days
        post = stockfish_expected_score_shortfall_log_reduction(
            elos[1], elos[2], opponent_elo
        ) / post_days
        return post - pre

    low = -4_000.0
    high = 4_000.0
    low_difference = difference(low)
    high_difference = difference(high)
    if low_difference * high_difference > 0:
        raise ValueError("no Stockfish opponent-anchor break-even")
    for _ in range(200):
        mid = (low + high) / 2
        mid_difference = difference(mid)
        if low_difference * mid_difference <= 0:
            high = mid
        else:
            low = mid
            low_difference = mid_difference
    return (low + high) / 2


def stockfish_snapshots() -> list[tuple[str, list[dict[str, str]], int, str]]:
    """Return the thread snapshot and the source-corrected audit window.

    The local CSV is the exact input to the thread chart. The live sensitivity
    applies only the locally sourced row-level delta that affects the matched
    window; 2,582 is the total row count of the canonical upstream array.
    """
    local = load_csv("problems/algorithms-stockfish/stockfish-ncm-elo.csv")
    if len(local) != 2_542:
        raise AssertionError("unexpected local Stockfish snapshot length")
    live = [dict(row) for row in local]
    delta = load_csv(
        "reviews/testingham-autoresearch-2026-08/sources/"
        "STOCKFISH-LIVE-WINDOW-DELTA.csv"
    )
    for change in delta:
        if change["operation"] == "add":
            live.append(
                {
                    "date": change["committer_timestamp"][:10],
                    "release": change["release"],
                    "elo_vs_sf15": change["standard_elo"],
                    "elo_err": change["standard_err"],
                }
            )
            continue
        if change["operation"] != "remove":
            raise AssertionError(
                f"unknown Stockfish delta operation: {change['operation']}"
            )
        matches = [
            index
            for index, row in enumerate(live)
            if row["date"] == change["committer_timestamp"][:10]
            and float(row["elo_vs_sf15"]) == float(change["standard_elo"])
            and float(row["elo_err"]) == float(change["standard_err"])
        ]
        if len(matches) != 1:
            raise AssertionError(f"Stockfish removal matched {len(matches)} rows")
        live.pop(matches[0])
    return [
        ("thread vendored", local, 2_542, "full local snapshot"),
        (
            "live through 2026-08-10",
            live,
            2_582,
            "local snapshot plus complete row delta affecting the matched window",
        ),
    ]


def break_even_floor(a: float, b: float, c: float, d1: int, d2: int) -> float:
    """Find the floor where adjacent windows have equal log pace."""

    def difference(floor: float) -> float:
        return (
            math.log((a - floor) / (b - floor)) / d1
            - math.log((b - floor) / (c - floor)) / d2
        )

    low = min(0.0, c - 100 * abs(c))
    high = math.nextafter(c, -math.inf)
    if difference(low) * difference(high) > 0:
        raise ValueError("no break-even floor below the latest value")
    for _ in range(200):
        mid = (low + high) / 2
        if difference(low) * difference(mid) <= 0:
            high = mid
        else:
            low = mid
    return (low + high) / 2


def equal_window_floor(a: float, b: float, c: float) -> float:
    """Fit a floor that forces equal residual factors in equal windows."""
    return (b * b - a * c) / (2 * b - a - c)


def daily_means(rows: list[dict[str, str]]) -> dict[date, float]:
    grouped: dict[date, list[float]] = defaultdict(list)
    for row in rows:
        grouped[parsed(row["date"])].append(float(row["elo_vs_sf15"]))
    return {day: statistics.mean(values) for day, values in grouped.items()}


def trailing_daily_mean(
    values: dict[date, float], boundary: date, days: int = 30
) -> float:
    earliest = boundary - timedelta(days=days - 1)
    selected = [value for day, value in values.items() if earliest <= day <= boundary]
    if not selected:
        raise ValueError(f"no daily means in trailing window ending {boundary}")
    return statistics.mean(selected)


def ols_slope(points: list[tuple[date, float]]) -> float:
    origin = points[0][0]
    xs = [(day - origin).days for day, _ in points]
    ys = [value for _, value in points]
    xbar = statistics.mean(xs)
    ybar = statistics.mean(ys)
    return sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys)) / sum(
        (x - xbar) ** 2 for x in xs
    )


def theil_sen_slope(points: list[tuple[date, float]]) -> float:
    slopes = []
    for index, (day_a, value_a) in enumerate(points):
        for day_b, value_b in points[index + 1 :]:
            delta = (day_b - day_a).days
            if delta:
                slopes.append((value_b - value_a) / delta)
    return statistics.median(slopes)


def fmt(value: object) -> object:
    if value is None:
        return ""
    if isinstance(value, float):
        return f"{value:.9f}".rstrip("0").rstrip(".")
    return value


def csv_text(fieldnames: list[str], rows: list[dict[str, object]]) -> str:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: fmt(row.get(key, "")) for key in fieldnames})
    return output.getvalue()


def window_rates() -> tuple[list[str], list[dict[str, object]]]:
    cifar = load_csv("problems/algorithms-cifar10/cifar-speedrun-records.csv")
    nano = load_csv("problems/algorithms-nanogpt/nanogpt-records.csv")
    enwik = load_csv("problems/algorithms-enwik9/enwik9-records.csv")

    lower_series = [
        (
            "CIFAR-10 including unacknowledged claim",
            "seconds above zero",
            standing_value(cifar, START, "seconds"),
            standing_value(cifar, CUTOFF, "seconds"),
            standing_value(cifar, END, "seconds"),
            "Latest point is an unacknowledged claim; accepted post factor is 1.",
        ),
        (
            "CIFAR-10 accepted claims only",
            "seconds above zero",
            standing_value(
                cifar,
                START,
                "seconds",
                predicate=lambda row: row["acknowledged"] == "yes",
            ),
            standing_value(
                cifar,
                CUTOFF,
                "seconds",
                predicate=lambda row: row["acknowledged"] == "yes",
            ),
            standing_value(
                cifar,
                END,
                "seconds",
                predicate=lambda row: row["acknowledged"] == "yes",
            ),
            "No accepted post-cutoff movement; the post factor is 1 at every floor below 1.99 seconds.",
        ),
        (
            "nanoGPT",
            "minutes above zero",
            standing_value(
                nano, START, "minutes", predicate=lambda row: row["kind"] == "record"
            ),
            standing_value(
                nano, CUTOFF, "minutes", predicate=lambda row: row["kind"] == "record"
            ),
            standing_value(
                nano, END, "minutes", predicate=lambda row: row["kind"] == "record"
            ),
            "Standing record carried to window boundaries.",
        ),
    ]
    fields = [
        "series",
        "metric",
        "start_date",
        "cutoff_date",
        "end_date",
        "start_value",
        "cutoff_value",
        "end_value",
        "pre_days",
        "post_days",
        "pre_annual_factor",
        "post_annual_factor",
        "post_pre_log_pace_ratio",
        "note",
    ]
    rows: list[dict[str, object]] = []
    d1 = (CUTOFF - START).days
    d2 = (END - CUTOFF).days
    for name, metric, a, b, c, note in lower_series:
        pre_pace = lower_pace(a, b, 0, d1)
        post_pace = lower_pace(b, c, 0, d2)
        rows.append(
            {
                "series": name,
                "metric": metric,
                "start_date": START,
                "cutoff_date": CUTOFF,
                "end_date": END,
                "start_value": a,
                "cutoff_value": b,
                "end_value": c,
                "pre_days": d1,
                "post_days": d2,
                "pre_annual_factor": factor_from_pace(pre_pace),
                "post_annual_factor": factor_from_pace(post_pace),
                "post_pre_log_pace_ratio": post_pace / pre_pace,
                "note": note,
            }
        )

    for label, stockfish, total_rows, scope in stockfish_snapshots():
        means = daily_means(stockfish)
        elos = [trailing_daily_mean(means, point) for point in (START, CUTOFF, END)]
        errors = [1 - expected_score(elo) for elo in elos]
        pre_pace = lower_pace(errors[0], errors[1], 0, d1)
        post_pace = lower_pace(errors[1], errors[2], 0, d2)
        rows.append(
            {
                "series": f"Stockfish ({label})",
                "metric": "30-day daily-mean expected-score error vs Stockfish 15",
                "start_date": START,
                "cutoff_date": CUTOFF,
                "end_date": END,
                "start_value": errors[0],
                "cutoff_value": errors[1],
                "end_value": errors[2],
                "pre_days": d1,
                "post_days": d2,
                "pre_annual_factor": factor_from_pace(pre_pace),
                "post_annual_factor": factor_from_pace(post_pace),
                "post_pre_log_pace_ratio": post_pace / pre_pace,
                "note": f"Elo anchors average daily means over the preceding 30 days; source reports {total_rows} total rows; {scope}.",
            }
        )

    hutter = [row for row in enwik if row["series"] == "hutter_enwik9"]
    a = standing_value(hutter, START, "total_bytes")
    b = standing_value(hutter, CUTOFF, "total_bytes")
    repo_end = standing_value(hutter, END, "total_bytes")
    if int(repo_end) != 109_190_109:
        raise AssertionError("unexpected local cmix-lex value")
    rows.append(
        {
            "series": "Hutter enwik9 awarded frontier only",
            "metric": "Hutter total bytes above zero",
            "start_date": START,
            "cutoff_date": CUTOFF,
            "end_date": END,
            "start_value": a,
            "cutoff_value": b,
            "end_value": b,
            "pre_days": d1,
            "post_days": d2,
            "pre_annual_factor": 1,
            "post_annual_factor": 1,
            "post_pre_log_pace_ratio": "undefined",
            "note": "The official awarded frontier has no movement in either window.",
        }
    )
    c = float(CMIX_LEX_AUTHOR_HUTTER_TOTAL)
    rows.append(
        {
            "series": "Hutter enwik9 including author-reported pending claim",
            "metric": "Hutter total bytes above zero",
            "start_date": START,
            "cutoff_date": CUTOFF,
            "end_date": END,
            "start_value": a,
            "cutoff_value": b,
            "end_value": c,
            "pre_days": d1,
            "post_days": d2,
            "pre_annual_factor": 1,
            "post_annual_factor": annual_factor(b, c, d2),
            "post_pre_log_pace_ratio": "undefined",
            "note": "Official awarded frontier is flat; end value is an unawarded author-reported total that adds the compressor omitted by the repository.",
        }
    )
    c = float(CMIX_LEX_COMMITTEE_HUTTER_TOTAL)
    rows.append(
        {
            "series": "Hutter enwik9 including committee-tested pending claim",
            "metric": "Hutter total bytes above zero",
            "start_date": START,
            "cutoff_date": CUTOFF,
            "end_date": END,
            "start_value": a,
            "cutoff_value": b,
            "end_value": c,
            "pre_days": d1,
            "post_days": d2,
            "pre_annual_factor": 1,
            "post_annual_factor": annual_factor(b, c, d2),
            "post_pre_log_pace_ratio": "undefined",
            "note": "Official awarded frontier is flat; end value is the unawarded committee-compiled and tested build announced when verification opened.",
        }
    )
    return fields, rows


def floor_sensitivity() -> tuple[list[str], list[dict[str, object]]]:
    cifar = load_csv("problems/algorithms-cifar10/cifar-speedrun-records.csv")
    nano = load_csv("problems/algorithms-nanogpt/nanogpt-records.csv")
    d1 = (CUTOFF - START).days
    d2 = (END - CUTOFF).days
    series = [
        (
            "CIFAR-10 including unacknowledged claim",
            standing_value(cifar, START, "seconds"),
            standing_value(cifar, CUTOFF, "seconds"),
            standing_value(cifar, END, "seconds"),
            date(2025, 8, 27),
            date(2026, 2, 1),
            date(2026, 7, 9),
        ),
        (
            "nanoGPT",
            standing_value(
                nano, START, "minutes", predicate=lambda row: row["kind"] == "record"
            ),
            standing_value(
                nano, CUTOFF, "minutes", predicate=lambda row: row["kind"] == "record"
            ),
            standing_value(
                nano, END, "minutes", predicate=lambda row: row["kind"] == "record"
            ),
            date(2025, 8, 19),
            date(2026, 2, 1),
            date(2026, 7, 17),
        ),
    ]
    fields = [
        "series",
        "analysis",
        "start_value",
        "mid_value",
        "end_value",
        "pre_days",
        "post_days",
        "assumed_floor",
        "floor_gap_below_latest",
        "pre_annual_factor",
        "post_annual_factor",
        "pre_half_life_years",
        "post_half_life_years",
        "interpretation",
    ]
    rows: list[dict[str, object]] = []
    for name, a, b, c, eq_start, eq_mid, eq_end in series:
        threshold = break_even_floor(a, b, c, d1, d2)
        for label, floor, interpretation in [
            (
                "matched windows, zero floor",
                0.0,
                "This is the transform already implicit in the log-runtime chart.",
            ),
            (
                "matched windows, break-even fitted floor",
                threshold,
                "Post and prior paces are equal by construction; this is not an estimated physical floor.",
            ),
        ]:
            pre = lower_pace(a, b, floor, d1)
            post = lower_pace(b, c, floor, d2)
            rows.append(
                {
                    "series": name,
                    "analysis": label,
                    "start_value": a,
                    "mid_value": b,
                    "end_value": c,
                    "pre_days": d1,
                    "post_days": d2,
                    "assumed_floor": floor,
                    "floor_gap_below_latest": c - floor,
                    "pre_annual_factor": factor_from_pace(pre),
                    "post_annual_factor": factor_from_pace(post),
                    "pre_half_life_years": half_life_from_pace(pre),
                    "post_half_life_years": half_life_from_pace(post),
                    "interpretation": interpretation,
                }
            )

        source = cifar if name.startswith("CIFAR-10") else nano
        value_key = "seconds" if name.startswith("CIFAR-10") else "minutes"
        predicate = (
            (lambda row: True)
            if name.startswith("CIFAR-10")
            else (lambda row: row["kind"] == "record")
        )
        eq_values = [
            standing_value(source, boundary, value_key, predicate=predicate)
            for boundary in (eq_start, eq_mid, eq_end)
        ]
        eq_floor = equal_window_floor(*eq_values)
        eq_days_1 = (eq_mid - eq_start).days
        eq_days_2 = (eq_end - eq_mid).days
        if eq_days_1 != eq_days_2:
            raise AssertionError("equal-window example is not equal")
        pre = lower_pace(eq_values[0], eq_values[1], eq_floor, eq_days_1)
        post = lower_pace(eq_values[1], eq_values[2], eq_floor, eq_days_2)
        rows.append(
            {
                "series": name,
                "analysis": "equal windows, constant-halving fitted floor",
                "start_value": eq_values[0],
                "mid_value": eq_values[1],
                "end_value": eq_values[2],
                "pre_days": eq_days_1,
                "post_days": eq_days_2,
                "assumed_floor": eq_floor,
                "floor_gap_below_latest": eq_values[2] - eq_floor,
                "pre_annual_factor": factor_from_pace(pre),
                "post_annual_factor": factor_from_pace(post),
                "pre_half_life_years": half_life_from_pace(pre),
                "post_half_life_years": half_life_from_pace(post),
                "interpretation": "The same three endpoints algebraically determine the floor, so the regular halving is tautological, not evidence.",
            }
        )
    return fields, rows


def period_normalization() -> tuple[list[str], list[dict[str, object]]]:
    nano = load_csv("problems/algorithms-nanogpt/nanogpt-records.csv")
    records = [row for row in nano if row["kind"] == "record"]
    periods = [
        {
            "label": "calendar 2025, arithmetic only",
            "start": date(2025, 1, 1),
            "end": date(2025, 12, 31),
            "elapsed": 365,
            "exposure": 365,
            "start_value": standing_value(records, date(2025, 1, 1), "minutes"),
            "end_value": standing_value(records, date(2025, 12, 31), "minutes"),
            "selected": [row for row in records if parsed(row["date"]).year == 2025],
            "comparable": "no",
            "note": "Crosses the documented February and May timing-rule remeasurements; not a measurement-comparable pace.",
        },
        {
            "label": "post-rule 2025 segment",
            "start": date(2025, 5, 24),
            "end": date(2025, 12, 31),
            "elapsed": 221,
            "exposure": 222,
            "start_value": 3.014,
            "end_value": standing_value(records, date(2025, 12, 31), "minutes"),
            "selected": [
                row
                for row in records
                if date(2025, 5, 24) <= parsed(row["date"]) <= date(2025, 12, 31)
            ],
            "comparable": "yes",
            "note": "Starts from the documented 3.014-minute re-timing baseline for record 21; elapsed pace uses the date difference and event exposure is inclusive.",
        },
        {
            "label": "2026 through last record",
            "start": date(2026, 1, 1),
            "end": date(2026, 7, 17),
            "elapsed": 197,
            "exposure": 198,
            "start_value": standing_value(records, date(2026, 1, 1), "minutes"),
            "end_value": standing_value(records, date(2026, 7, 17), "minutes"),
            "selected": [
                row
                for row in records
                if date(2026, 1, 1) <= parsed(row["date"]) <= date(2026, 7, 17)
            ],
            "comparable": "yes",
            "note": "Elapsed pace uses the date difference; record-event exposure includes both endpoint dates.",
        },
        {
            "label": "2026 carried through thread date",
            "start": date(2026, 1, 1),
            "end": END,
            "elapsed": (END - date(2026, 1, 1)).days,
            "exposure": (END - date(2026, 1, 1)).days + 1,
            "start_value": standing_value(records, date(2026, 1, 1), "minutes"),
            "end_value": standing_value(records, END, "minutes"),
            "selected": [
                row for row in records if date(2026, 1, 1) <= parsed(row["date"]) <= END
            ],
            "comparable": "yes",
            "note": "Carries the July 17 standing record through August 11; elapsed pace uses the date difference and event exposure is inclusive.",
        },
        {
            "label": "post-cutoff",
            "start": CUTOFF,
            "end": END,
            "elapsed": (END - CUTOFF).days,
            "exposure": (END - CUTOFF).days,
            "start_value": standing_value(records, CUTOFF, "minutes"),
            "end_value": standing_value(records, END, "minutes"),
            "selected": [row for row in records if CUTOFF < parsed(row["date"]) <= END],
            "comparable": "yes",
            "note": "Events run from February 12 through August 11 because the starting standing is measured at the February 11 cutoff.",
        },
    ]
    fields = [
        "series",
        "period",
        "start_date",
        "end_date",
        "elapsed_days",
        "event_exposure_days",
        "start_minutes",
        "end_minutes",
        "raw_factor",
        "annual_factor",
        "record_rows",
        "unique_record_dates",
        "annualized_record_rows",
        "annualized_unique_dates",
        "measurement_comparable",
        "note",
    ]
    rows: list[dict[str, object]] = []
    for period in periods:
        selected = period["selected"]
        start_value = period["start_value"]
        end_value = period["end_value"]
        rows.append(
            {
                "series": "nanoGPT",
                "period": period["label"],
                "start_date": period["start"],
                "end_date": period["end"],
                "elapsed_days": period["elapsed"],
                "event_exposure_days": period["exposure"],
                "start_minutes": start_value,
                "end_minutes": end_value,
                "raw_factor": start_value / end_value,
                "annual_factor": annual_factor(
                    start_value, end_value, period["elapsed"]
                ),
                "record_rows": len(selected),
                "unique_record_dates": len({row["date"] for row in selected}),
                "annualized_record_rows": len(selected)
                * YEAR_DAYS
                / period["exposure"],
                "annualized_unique_dates": len({row["date"] for row in selected})
                * YEAR_DAYS
                / period["exposure"],
                "measurement_comparable": period["comparable"],
                "note": period["note"],
            }
        )
    return fields, rows


def stockfish_trends() -> tuple[list[str], list[dict[str, object]]]:
    fields = [
        "snapshot",
        "source_scope",
        "period",
        "start_date",
        "end_date",
        "analysis_rows",
        "source_total_rows",
        "source_latest_date",
        "anchor_latest_observation_date",
        "tested_dates",
        "anchor_support_dates",
        "ols_elo_per_year",
        "theil_sen_elo_per_year",
        "anchor_elo_30d_mean",
        "anchor_expected_score",
        "anchor_expected_score_error",
    ]
    rows: list[dict[str, object]] = []
    for snapshot, stockfish, total_rows, scope in stockfish_snapshots():
        means = daily_means(stockfish)
        windows = [
            ("prior", START, CUTOFF, START),
            ("post", CUTOFF, END, END),
        ]
        for label, start, end, anchor in windows:
            points = sorted(
                (day, value)
                for day, value in means.items()
                if (start <= day <= end if label == "prior" else start < day <= end)
            )
            anchor_elo = trailing_daily_mean(means, anchor)
            latest_at_anchor = max(day for day in means if day <= anchor)
            anchor_earliest = anchor - timedelta(days=29)
            anchor_support = sum(anchor_earliest <= day <= anchor for day in means)
            score = expected_score(anchor_elo)
            rows.append(
                {
                    "snapshot": snapshot,
                    "source_scope": scope,
                    "period": label,
                    "start_date": start,
                    "end_date": end,
                    "analysis_rows": len(stockfish),
                    "source_total_rows": total_rows,
                    "source_latest_date": max(means),
                    "anchor_latest_observation_date": latest_at_anchor,
                    "tested_dates": len(points),
                    "anchor_support_dates": anchor_support,
                    "ols_elo_per_year": ols_slope(points) * YEAR_DAYS,
                    "theil_sen_elo_per_year": theil_sen_slope(points) * YEAR_DAYS,
                    "anchor_elo_30d_mean": anchor_elo,
                    "anchor_expected_score": score,
                    "anchor_expected_score_error": 1 - score,
                }
            )
        cutoff_elo = trailing_daily_mean(means, CUTOFF)
        cutoff_score = expected_score(cutoff_elo)
        rows.append(
            {
                "snapshot": snapshot,
                "source_scope": scope,
                "period": "cutoff anchor only",
                "start_date": CUTOFF,
                "end_date": CUTOFF,
                "analysis_rows": len(stockfish),
                "source_total_rows": total_rows,
                "source_latest_date": max(means),
                "anchor_latest_observation_date": max(
                    day for day in means if day <= CUTOFF
                ),
                "tested_dates": "",
                "anchor_support_dates": sum(
                    CUTOFF - timedelta(days=29) <= day <= CUTOFF for day in means
                ),
                "ols_elo_per_year": "",
                "theil_sen_elo_per_year": "",
                "anchor_elo_30d_mean": cutoff_elo,
                "anchor_expected_score": cutoff_score,
                "anchor_expected_score_error": 1 - cutoff_score,
            }
        )
    return fields, rows


def stockfish_anchor_sensitivity() -> tuple[list[str], list[dict[str, object]]]:
    """Compare formal expected-score shortfall while preserving Elo invariants."""
    d1 = (CUTOFF - START).days
    d2 = (END - CUTOFF).days
    snapshots = stockfish_snapshots()
    thread_means = daily_means(snapshots[0][1])
    thread_elos = [
        trailing_daily_mean(thread_means, point) for point in (START, CUTOFF, END)
    ]
    break_even = stockfish_break_even_opponent(thread_elos, d1, d2)
    if not math.isclose(
        stockfish_shortfall_pace_ratio(thread_elos, break_even, d1, d2),
        1,
        rel_tol=1e-12,
    ):
        raise AssertionError("Stockfish break-even opponent is not break-even")

    fields = [
        "snapshot",
        "source_scope",
        "opponent_anchor",
        "opponent_elo_vs_sf15",
        "start_engine_elo_vs_sf15",
        "cutoff_engine_elo_vs_sf15",
        "end_engine_elo_vs_sf15",
        "cutoff_expected_score_vs_opponent",
        "cutoff_expected_score_shortfall",
        "pre_days",
        "post_days",
        "pre_annual_shortfall_reduction_factor",
        "post_annual_shortfall_reduction_factor",
        "post_pre_log_shortfall_pace_ratio",
        "pre_annual_elo_gain",
        "post_annual_elo_gain",
        "post_pre_elo_pace_ratio",
        "note",
    ]
    rows: list[dict[str, object]] = []
    selected_opponents = [
        ("analytic weak-opponent limit", "-infinity"),
        ("200 Elo below Stockfish 15", -200.0),
        ("Stockfish 15 (source-native)", 0.0),
        ("100 Elo above Stockfish 15", 100.0),
        ("thread break-even opponent", break_even),
        ("200 Elo above Stockfish 15", 200.0),
        ("400 Elo above Stockfish 15", 400.0),
        ("analytic strong-opponent limit", "+infinity"),
    ]
    scale = math.log(10) / 400
    for snapshot, stockfish, _total_rows, scope in snapshots:
        means = daily_means(stockfish)
        elos = [
            trailing_daily_mean(means, point) for point in (START, CUTOFF, END)
        ]
        pre_annual_elo_gain = (elos[1] - elos[0]) * YEAR_DAYS / d1
        post_annual_elo_gain = (elos[2] - elos[1]) * YEAR_DAYS / d2
        elo_pace_ratio = post_annual_elo_gain / pre_annual_elo_gain
        strong_opponent_ratio = (
            (math.exp(scale * elos[2]) - math.exp(scale * elos[1])) / d2
        ) / (
            (math.exp(scale * elos[1]) - math.exp(scale * elos[0])) / d1
        )
        if snapshot == "thread vendored" and not (
            elo_pace_ratio < 1 < strong_opponent_ratio
        ):
            raise AssertionError("thread opponent limits do not straddle one")
        if snapshot == "live through 2026-08-10" and not (
            1 < elo_pace_ratio and 1 < strong_opponent_ratio
        ):
            raise AssertionError("live opponent limits are not both above one")
        snapshot_row_start = len(rows)
        for anchor, opponent in selected_opponents:
            if opponent == "-infinity":
                pre_shortfall_factor = math.exp(
                    scale * (elos[1] - elos[0]) * YEAR_DAYS / d1
                )
                post_shortfall_factor = math.exp(
                    scale * (elos[2] - elos[1]) * YEAR_DAYS / d2
                )
                cutoff_score = 1.0
                cutoff_shortfall = 0.0
                shortfall_pace_ratio = elo_pace_ratio
                note = (
                    "Analytic limit as the opponent becomes arbitrarily weak; "
                    "the formal expected-score shortfall pace ratio converges "
                    "to the Elo pace ratio."
                )
            elif opponent == "+infinity":
                pre_shortfall_factor = 1.0
                post_shortfall_factor = 1.0
                cutoff_score = 0.0
                cutoff_shortfall = 1.0
                shortfall_pace_ratio = strong_opponent_ratio
                note = (
                    "Analytic limit as the opponent becomes arbitrarily strong; "
                    "each formal expected-score shortfall reduction factor "
                    "converges to 1 while their log-pace ratio has the reported "
                    "limit."
                )
            else:
                pre_shortfall_reduction = (
                    stockfish_expected_score_shortfall_log_reduction(
                        elos[0], elos[1], opponent
                    )
                )
                post_shortfall_reduction = (
                    stockfish_expected_score_shortfall_log_reduction(
                        elos[1], elos[2], opponent
                    )
                )
                pre_shortfall_factor = math.exp(
                    pre_shortfall_reduction * YEAR_DAYS / d1
                )
                post_shortfall_factor = math.exp(
                    post_shortfall_reduction * YEAR_DAYS / d2
                )
                cutoff_score = expected_score(elos[1] - opponent)
                cutoff_shortfall = 1 - cutoff_score
                shortfall_pace_ratio = (
                    (post_shortfall_reduction / d2)
                    / (pre_shortfall_reduction / d1)
                )
                if anchor == "thread break-even opponent":
                    note = (
                        "The formal expected-score shortfall break-even opponent "
                        "is solved from the vendored thread endpoints and reused "
                        "unchanged for both snapshots."
                    )
                elif opponent == 0:
                    note = (
                        "This formal expected-score shortfall uses the source "
                        "opponent but is not distance to optimal chess."
                    )
                else:
                    note = (
                        "Formal expected-score shortfall sensitivity; changing "
                        "the opponent changes the estimand."
                    )
            rows.append(
                {
                    "snapshot": snapshot,
                    "source_scope": scope,
                    "opponent_anchor": anchor,
                    "opponent_elo_vs_sf15": opponent,
                    "start_engine_elo_vs_sf15": elos[0],
                    "cutoff_engine_elo_vs_sf15": elos[1],
                    "end_engine_elo_vs_sf15": elos[2],
                    "cutoff_expected_score_vs_opponent": cutoff_score,
                    "cutoff_expected_score_shortfall": cutoff_shortfall,
                    "pre_days": d1,
                    "post_days": d2,
                    "pre_annual_shortfall_reduction_factor": pre_shortfall_factor,
                    "post_annual_shortfall_reduction_factor": (
                        post_shortfall_factor
                    ),
                    "post_pre_log_shortfall_pace_ratio": shortfall_pace_ratio,
                    "pre_annual_elo_gain": pre_annual_elo_gain,
                    "post_annual_elo_gain": post_annual_elo_gain,
                    "post_pre_elo_pace_ratio": elo_pace_ratio,
                    "note": note,
                }
            )
        snapshot_rows = rows[snapshot_row_start:]
        for field in (
            "pre_annual_elo_gain",
            "post_annual_elo_gain",
            "post_pre_elo_pace_ratio",
        ):
            if len({row[field] for row in snapshot_rows}) != 1:
                raise AssertionError(f"opponent changed invariant {field}")
    return fields, rows


def source_corrections() -> tuple[list[str], list[dict[str, object]]]:
    gurobi = load_csv("problems/algorithms-gurobi/gurobi-milp-speedups.csv")
    enwik = load_csv("problems/algorithms-enwik9/enwik9-records.csv")
    local_v13 = float(
        next(row for row in gurobi if row["release"] == "v13")["release_speedup"]
    )
    local_cmix = int(
        next(row for row in enwik if row["program"] == "cmix-lex")["total_bytes"]
    )
    before_v13 = math.prod(
        float(row["release_speedup"]) for row in gurobi if row["release"] != "v13"
    )
    fields = [
        "series",
        "item",
        "repository_value",
        "audit_value",
        "repository_derived",
        "audit_derived",
        "derived_metric",
        "effect",
        "primary_source",
    ]
    rows = [
        {
            "series": "Gurobi",
            "item": "v13 overall MIP release speedup",
            "repository_value": local_v13,
            "audit_value": GUROBI_V13_CORRECTED,
            "repository_derived": before_v13 * local_v13,
            "audit_derived": before_v13 * GUROBI_V13_CORRECTED,
            "derived_metric": "chained cumulative speedup factor using the other three local inputs",
            "effect": "Repository assigned LP's 0.6% overall figure to MIP; MIP is 8.2% overall and 15.9% on hard models.",
            "primary_source": "https://web.archive.org/web/20251127034427id_/https://www.gurobi.com/whats-new-gurobi-13-0/",
        },
        {
            "series": "Hutter enwik9",
            "item": "cmix-lex author-reported pending total bytes",
            "repository_value": local_cmix,
            "audit_value": CMIX_LEX_AUTHOR_HUTTER_TOTAL,
            "repository_derived": 1 - local_cmix / 110_793_128,
            "audit_derived": 1 - CMIX_LEX_AUTHOR_HUTTER_TOTAL / 110_793_128,
            "derived_metric": "fractional improvement over the prior Hutter total",
            "effect": "Repository used archive-only bytes; the author's Hutter total adds the 459,938-byte compressor.",
            "primary_source": "https://raw.githubusercontent.com/blahem/cmix-lex/370e698f7ea62168cc64326ff97950c3dc212691/README.md",
        },
        {
            "series": "Hutter enwik9",
            "item": "cmix-lex committee-tested pending total bytes",
            "repository_value": local_cmix,
            "audit_value": CMIX_LEX_COMMITTEE_HUTTER_TOTAL,
            "repository_derived": 1 - local_cmix / 110_793_128,
            "audit_derived": 1 - CMIX_LEX_COMMITTEE_HUTTER_TOTAL / 110_793_128,
            "derived_metric": "fractional improvement over the prior Hutter total",
            "effect": "The committee-compiled and tested build uses a 470,599-byte compressor and 109,201,040-byte archive; credit allocation remained disputed during verification.",
            "primary_source": "https://groups.google.com/g/Hutter-Prize/c/HTCx_bC9C5M",
        },
    ]
    return fields, rows


def nanogpt_ai_steps() -> tuple[list[str], list[dict[str, object]]]:
    records = [
        row
        for row in load_csv("problems/algorithms-nanogpt/nanogpt-records.csv")
        if row["kind"] == "record"
    ]
    fields = [
        "record",
        "date",
        "ai_system",
        "previous_minutes",
        "ai_minutes",
        "immediate_improvement_percent",
        "days_until_next_record",
        "next_record_agent",
    ]
    rows: list[dict[str, object]] = []
    for index, row in enumerate(records):
        if row["agent"] != "ai":
            continue
        previous = records[index - 1]
        next_row = records[index + 1] if index + 1 < len(records) else None
        rows.append(
            {
                "record": row["record"],
                "date": row["date"],
                "ai_system": row["ai_system"],
                "previous_minutes": float(previous["minutes"]),
                "ai_minutes": float(row["minutes"]),
                "immediate_improvement_percent": 100
                * (1 - float(row["minutes"]) / float(previous["minutes"])),
                "days_until_next_record": (
                    parsed(next_row["date"]) - parsed(row["date"])
                ).days
                if next_row
                else None,
                "next_record_agent": next_row["agent"] if next_row else "",
            }
        )
    return fields, rows


def scale_classification() -> tuple[list[str], list[dict[str, object]]]:
    fields = [
        "series",
        "native_metric",
        "bound_status",
        "is_native_0_to_100",
        "defensible_remaining_quantity",
        "finding",
    ]
    rows = [
        {
            "series": "CIFAR-10",
            "native_metric": "seconds to fixed 94% accuracy",
            "bound_status": "lower bounded; practical optimum unknown",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "seconds minus an externally justified runtime floor",
            "finding": "Current log(seconds) plot is the zero-floor case.",
        },
        {
            "series": "nanoGPT",
            "native_metric": "minutes to fixed validation loss",
            "bound_status": "lower bounded; practical optimum unknown",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "minutes minus an externally justified runtime floor",
            "finding": "Current log(minutes) plot is the zero-floor case.",
        },
        {
            "series": "Stockfish",
            "native_metric": "Elo versus Stockfish 15",
            "bound_status": "unbounded",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "formal 100%-score shortfall against a specified fixed opponent",
            "finding": "Elo pace is anchor-invariant; formal shortfall pace is opponent-specific and is not distance to optimal chess.",
        },
        {
            "series": "Hutter enwik9",
            "native_metric": "archive plus compressor bytes",
            "bound_status": "lower bounded; optimal description length unknown",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "bytes minus a known optimum, if one existed",
            "finding": "Compressed bytes are already the zero-floor remainder up to constant scaling.",
        },
        {
            "series": "Gurobi",
            "native_metric": "cumulative speedup factor",
            "bound_status": "positive and unbounded",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "relative runtime, equal to inverse speedup",
            "finding": "Log speedup is negative log relative runtime.",
        },
        {
            "series": "CVRPLIB",
            "native_metric": "objective events and proofs in a 100-instance cohort",
            "bound_status": "proof count has denominator 100; objective events do not",
            "is_native_0_to_100": "partly",
            "defensible_remaining_quantity": "100 minus distinct proven instances",
            "finding": "78 instances remain unproven at all three matched-window dates.",
        },
        {
            "series": "MIPLIB",
            "native_metric": "repeated solution updates",
            "bound_status": "no denominator in aggregate CSV",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "requires instance-level objectives and bounds",
            "finding": "Cumulative update count already exceeds 100 and is not remaining error.",
        },
        {
            "series": "ECDSA.fail",
            "native_metric": "Toffoli count times peak qubits",
            "bound_status": "positive; optimum unknown",
            "is_native_0_to_100": "no",
            "defensible_remaining_quantity": "score minus a known optimum, if one existed",
            "finding": "Current chart already uses log(score). The contest predates the thread, but this repository series was added afterward.",
        },
    ]
    return fields, rows


def cvrplib_remaining() -> tuple[list[str], list[dict[str, object]]]:
    records = load_csv("problems/algorithms-cvrplib/cvrplib-x-frontier.csv")
    fields = ["date", "distinct_proven_instances", "unproven_of_100"]
    rows = []
    for boundary in (START, CUTOFF, END):
        proved = {
            row["instance"]
            for row in records
            if parsed(row["recorded_date"]) <= boundary
            and row["event_type"] == "optimality_proof"
        }
        rows.append(
            {
                "date": boundary,
                "distinct_proven_instances": len(proved),
                "unproven_of_100": 100 - len(proved),
            }
        )
    return fields, rows


def outputs() -> dict[str, str]:
    builders = {
        "matched-window-rates.csv": window_rates,
        "floor-sensitivity.csv": floor_sensitivity,
        "nanogpt-period-normalization.csv": period_normalization,
        "stockfish-trends.csv": stockfish_trends,
        "stockfish-anchor-sensitivity.csv": stockfish_anchor_sensitivity,
        "source-corrections.csv": source_corrections,
        "nanogpt-ai-steps.csv": nanogpt_ai_steps,
        "scale-classification.csv": scale_classification,
        "cvrplib-remaining.csv": cvrplib_remaining,
    }
    return {name: csv_text(*builder()) for name, builder in builders.items()}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify committed derived CSVs instead of rewriting them",
    )
    args = parser.parse_args()
    generated = outputs()
    if args.check:
        mismatches = []
        for name, content in generated.items():
            path = DERIVED / name
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                mismatches.append(name)
        if mismatches:
            print("stale derived files: " + ", ".join(mismatches), file=sys.stderr)
            return 1
        print(f"ok: {len(generated)} derived files are current")
        return 0

    DERIVED.mkdir(parents=True, exist_ok=True)
    for name, content in generated.items():
        (DERIVED / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(generated)} files to {DERIVED.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
