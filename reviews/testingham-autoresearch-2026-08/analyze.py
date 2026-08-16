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
CMIX_LEX_HUTTER_CORRECTED = 109_650_047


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
        row
        for row in rows
        if predicate(row) and parsed(row[date_key]) <= boundary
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


def break_even_floor(a: float, b: float, c: float, d1: int, d2: int) -> float:
    """Find the floor where adjacent windows have equal log pace."""

    def difference(floor: float) -> float:
        return math.log((a - floor) / (b - floor)) / d1 - math.log(
            (b - floor) / (c - floor)
        ) / d2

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


def trailing_daily_mean(values: dict[date, float], boundary: date, days: int = 30) -> float:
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
    stockfish = load_csv("problems/algorithms-stockfish/stockfish-ncm-elo.csv")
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
            "nanoGPT",
            "minutes above zero",
            standing_value(nano, START, "minutes", predicate=lambda row: row["kind"] == "record"),
            standing_value(nano, CUTOFF, "minutes", predicate=lambda row: row["kind"] == "record"),
            standing_value(nano, END, "minutes", predicate=lambda row: row["kind"] == "record"),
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

    means = daily_means(stockfish)
    elos = [trailing_daily_mean(means, point) for point in (START, CUTOFF, END)]
    errors = [1 - expected_score(elo) for elo in elos]
    pre_pace = lower_pace(errors[0], errors[1], 0, d1)
    post_pace = lower_pace(errors[1], errors[2], 0, d2)
    rows.append(
        {
            "series": "Stockfish",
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
            "note": "Elo anchors are daily means averaged over the preceding 30 calendar days.",
        }
    )

    hutter = [row for row in enwik if row["series"] == "hutter_enwik9"]
    a = standing_value(hutter, START, "total_bytes")
    b = standing_value(hutter, CUTOFF, "total_bytes")
    repo_end = standing_value(hutter, END, "total_bytes")
    if int(repo_end) != 109_190_109:
        raise AssertionError("unexpected local cmix-lex value")
    c = float(CMIX_LEX_HUTTER_CORRECTED)
    rows.append(
        {
            "series": "Hutter enwik9 including corrected pending claim",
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
            "note": "Official awarded frontier is flat; end value is an unawarded pending claim and corrects the repository's archive-only value.",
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
            "CIFAR-10",
            standing_value(cifar, START, "seconds"),
            standing_value(cifar, CUTOFF, "seconds"),
            standing_value(cifar, END, "seconds"),
            date(2025, 8, 27),
            date(2026, 2, 1),
            date(2026, 7, 9),
        ),
        (
            "nanoGPT",
            standing_value(nano, START, "minutes", predicate=lambda row: row["kind"] == "record"),
            standing_value(nano, CUTOFF, "minutes", predicate=lambda row: row["kind"] == "record"),
            standing_value(nano, END, "minutes", predicate=lambda row: row["kind"] == "record"),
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

        source = cifar if name == "CIFAR-10" else nano
        value_key = "seconds" if name == "CIFAR-10" else "minutes"
        predicate = (lambda row: True) if name == "CIFAR-10" else (lambda row: row["kind"] == "record")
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
        ("calendar 2025", date(2025, 1, 1), date(2025, 12, 31), 365, 2025),
        ("2026 through last record", date(2026, 1, 1), date(2026, 7, 17), 197, 2026),
        ("2026 carried through thread date", date(2026, 1, 1), END, (END - date(2026, 1, 1)).days, 2026),
        ("post-cutoff", CUTOFF, END, (END - CUTOFF).days, 2026),
    ]
    fields = [
        "series",
        "period",
        "start_date",
        "end_date",
        "elapsed_days",
        "start_minutes",
        "end_minutes",
        "raw_factor",
        "annual_factor",
        "record_rows",
        "unique_record_dates",
        "annualized_record_rows",
        "annualized_unique_dates",
    ]
    rows: list[dict[str, object]] = []
    for label, period_start, period_end, elapsed, year in periods:
        start_value = standing_value(records, period_start, "minutes")
        end_value = standing_value(records, period_end, "minutes")
        if label == "post-cutoff":
            selected = [row for row in records if CUTOFF < parsed(row["date"]) <= END]
        else:
            selected = [
                row
                for row in records
                if parsed(row["date"]).year == year and parsed(row["date"]) <= period_end
            ]
        rows.append(
            {
                "series": "nanoGPT",
                "period": label,
                "start_date": period_start,
                "end_date": period_end,
                "elapsed_days": elapsed,
                "start_minutes": start_value,
                "end_minutes": end_value,
                "raw_factor": start_value / end_value,
                "annual_factor": annual_factor(start_value, end_value, elapsed),
                "record_rows": len(selected),
                "unique_record_dates": len({row["date"] for row in selected}),
                "annualized_record_rows": len(selected) * YEAR_DAYS / elapsed,
                "annualized_unique_dates": len({row["date"] for row in selected}) * YEAR_DAYS / elapsed,
            }
        )
    return fields, rows


def stockfish_trends() -> tuple[list[str], list[dict[str, object]]]:
    stockfish = load_csv("problems/algorithms-stockfish/stockfish-ncm-elo.csv")
    means = daily_means(stockfish)
    fields = [
        "period",
        "start_date",
        "end_date",
        "tested_dates",
        "ols_elo_per_year",
        "theil_sen_elo_per_year",
        "anchor_elo_30d_mean",
        "anchor_expected_score",
        "anchor_expected_score_error",
    ]
    rows: list[dict[str, object]] = []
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
        score = expected_score(anchor_elo)
        rows.append(
            {
                "period": label,
                "start_date": start,
                "end_date": end,
                "tested_dates": len(points),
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
            "period": "cutoff anchor only",
            "start_date": CUTOFF,
            "end_date": CUTOFF,
            "tested_dates": "",
            "ols_elo_per_year": "",
            "theil_sen_elo_per_year": "",
            "anchor_elo_30d_mean": cutoff_elo,
            "anchor_expected_score": cutoff_score,
            "anchor_expected_score_error": 1 - cutoff_score,
        }
    )
    return fields, rows


def source_corrections() -> tuple[list[str], list[dict[str, object]]]:
    gurobi = load_csv("problems/algorithms-gurobi/gurobi-milp-speedups.csv")
    enwik = load_csv("problems/algorithms-enwik9/enwik9-records.csv")
    local_v13 = float(next(row for row in gurobi if row["release"] == "v13")["release_speedup"])
    local_cmix = int(next(row for row in enwik if row["program"] == "cmix-lex")["total_bytes"])
    before_v13 = math.prod(
        float(row["release_speedup"]) for row in gurobi if row["release"] != "v13"
    )
    fields = [
        "series",
        "item",
        "repository_value",
        "corrected_value",
        "repository_derived",
        "corrected_derived",
        "effect",
        "primary_source",
    ]
    rows = [
        {
            "series": "Gurobi",
            "item": "v13 overall MIP release speedup",
            "repository_value": local_v13,
            "corrected_value": GUROBI_V13_CORRECTED,
            "repository_derived": before_v13 * local_v13,
            "corrected_derived": before_v13 * GUROBI_V13_CORRECTED,
            "effect": "Repository assigned LP's 0.6% overall figure to MIP; MIP is 8.2% overall and 15.9% on hard models.",
            "primary_source": "https://web.archive.org/web/20251127034427id_/https://www.gurobi.com/whats-new-gurobi-13-0/",
        },
        {
            "series": "Hutter enwik9",
            "item": "cmix-lex pending total bytes",
            "repository_value": local_cmix,
            "corrected_value": CMIX_LEX_HUTTER_CORRECTED,
            "repository_derived": 1 - local_cmix / 110_793_128,
            "corrected_derived": 1 - CMIX_LEX_HUTTER_CORRECTED / 110_793_128,
            "effect": "Repository used archive-only bytes; Hutter total adds the 459,938-byte compressor.",
            "primary_source": "https://github.com/blahem/cmix-lex/blob/main/README.md",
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
            "defensible_remaining_quantity": "optional fixed-opponent expected-score error",
            "finding": "Elo is already proportional to log score odds; 100 minus Elo is invalid.",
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
            "finding": "Current chart already uses log(score). This contest postdates the thread.",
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
