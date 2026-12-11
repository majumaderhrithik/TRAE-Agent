#!/usr/bin/env python3
"""Command-line entry point for research_stats."""

import json
import math
import sys

from research_stats import mean


def _parse_args(argv):
    use_json = False
    raw_numbers = []

    for arg in argv:
        if arg in ("-json", "--json"):
            use_json = True
        else:
            raw_numbers.append(arg)

    if not raw_numbers:
        raise ValueError(
            "Input error: no numbers provided. Provide at least one number."
        )

    numbers = []
    for raw in raw_numbers:
        try:
            value = float(raw)
        except ValueError:
            raise ValueError(
                f"Input error: '{raw}' is not a valid number."
            ) from None

        if not math.isfinite(value):
            raise ValueError(
                f"Input error: '{raw}' is not a finite number; "
                "NaN and infinity are not allowed."
            )

        numbers.append(value)

    return numbers, use_json


def _clean_number(value):
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv

    try:
        numbers, use_json = _parse_args(argv)
        result = {
            "count": len(numbers),
            "mean": _clean_number(mean(numbers)),
            "min": _clean_number(min(numbers)),
            "max": _clean_number(max(numbers)),
        }
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if use_json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(
            f"count={result['count']}, mean={result['mean']}, "
            f"min={result['min']}, max={result['max']}"
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())