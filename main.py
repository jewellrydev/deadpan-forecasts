#!/usr/bin/env python3
"""Fogmere — entry for Deadpan Forecasts for Cities That Do Not Exist on make.fun.

Prints exactly one line (at most 160 characters): a deadpan weather
forecast for a city that does not exist.
"""

LINE = "Fogmere expects light rain turning to heavier rain by noon, with a 70% chance residents will deny that they live here."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 160
    print(LINE)


if __name__ == "__main__":
    main()
