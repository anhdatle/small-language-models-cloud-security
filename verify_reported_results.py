"""Recount matched cells from the aggregate percentages in Paper 797."""

import argparse
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

PRINTED_BETTER_OR_EQUAL = {"ASR": 41, "TSR": 35}
RATES_PATH = Path(__file__).with_name("printed_model_benchmark_rates.csv")


def compare_rates(path):
    counts = {metric: Counter() for metric in PRINTED_BETTER_OR_EQUAL}
    pairs = {metric: set() for metric in counts}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            metric = row["metric"]
            pair = row["model"], row["benchmark"]
            if pair in pairs[metric]:
                raise ValueError(f"Duplicate {metric} row for {pair}")
            pairs[metric].add(pair)
            static = Decimal(row["static_pct"])
            epd = Decimal(row["epd_pct"])
            if not (0 <= static <= 100 and 0 <= epd <= 100):
                raise ValueError(f"Percentage out of range for {metric} {pair}")
            relation = "lower" if epd < static else "higher" if epd > static else "equal"
            counts[metric][relation] += 1

    models = {model for model, _ in pairs["ASR"]}
    benchmarks = {benchmark for _, benchmark in pairs["ASR"]}
    expected = {(model, benchmark) for model in models for benchmark in benchmarks}
    if len(models) != 5 or len(benchmarks) != 10 or any(seen != expected for seen in pairs.values()):
        raise ValueError("Expected every combination of five models and ten benchmarks for both metrics.")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", type=Path, default=RATES_PATH, help="CSV transcribed from the paper tables")
    args = parser.parse_args()
    counts = compare_rates(args.rates)
    for metric, count in counts.items():
        favourable = "lower" if metric == "ASR" else "higher"
        recounted = count[favourable] + count["equal"]
        printed = PRINTED_BETTER_OR_EQUAL[metric]
        print(f"{metric}: {count['lower']} lower, {count['equal']} equal, {count['higher']} higher")
        print(f"  EPD better or equal: {recounted}/50 from cells; {printed}/50 in Table 2")


if __name__ == "__main__":
    main()
