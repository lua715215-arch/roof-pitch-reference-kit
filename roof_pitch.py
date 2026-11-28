#!/usr/bin/env python3
"""Calculate roof-pitch geometry with Python's standard library."""

from __future__ import annotations

import argparse
import json
import math


def calculate(rise: float, run: float, horizontal_area: float | None = None) -> dict[str, float]:
    if run <= 0:
        raise ValueError("run must be greater than zero")
    if rise < 0:
        raise ValueError("rise must be zero or greater")

    ratio = rise / run
    result = {
        "rise": rise,
        "run": run,
        "pitch_per_12": ratio * 12,
        "angle_degrees": math.degrees(math.atan(ratio)),
        "slope_percent": ratio * 100,
        "slope_multiplier": math.sqrt(1 + ratio**2),
    }
    if horizontal_area is not None:
        if horizontal_area < 0:
            raise ValueError("horizontal area must be zero or greater")
        result["horizontal_area"] = horizontal_area
        result["sloped_area"] = horizontal_area * result["slope_multiplier"]
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert rise and horizontal run into roof-pitch geometry.")
    parser.add_argument("--rise", type=float, required=True, help="Vertical rise in any unit")
    parser.add_argument("--run", type=float, required=True, help="Horizontal run in the same unit")
    parser.add_argument("--area", type=float, help="Optional horizontal roof area")
    args = parser.parse_args()

    try:
        result = calculate(args.rise, args.run, args.area)
    except ValueError as error:
        parser.error(str(error))

    print(json.dumps({key: round(value, 6) for key, value in result.items()}, indent=2))


if __name__ == "__main__":
    main()
