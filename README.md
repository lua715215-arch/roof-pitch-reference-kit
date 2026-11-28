# Roof Pitch Reference Kit

A compact, reusable reference for roof-pitch geometry. It provides transparent formulas, a machine-readable pitch table, and a field checklist for recording a pitch before using it in a material or rafter calculation.

## Run the calculator

Python 3 is the only requirement. The command accepts rise and horizontal run in the same unit, plus an optional horizontal area:

```bash
python roof_pitch.py --rise 6 --run 12 --area 1000
```

It prints the normalized X:12 pitch, angle, slope percentage, slope multiplier, and sloped area as JSON. Run the included tests with:

```bash
python -m unittest discover -s tests
```

## What is included

- `data/pitch-factors.csv` — common X:12 pitches, their angle in degrees, grade percentage, and slope multiplier.
- `roof_pitch.py` — dependency-free command-line calculator for rise, run, angle, percentage, multiplier, and area.
- `tests/test_roof_pitch.py` — reproducible checks for a 6:12 example and invalid input.
- `docs/measurement-record.md` — a field record for rise, horizontal run, units, reference edge, and repeated checks.
- `docs/birdsmouth-layout-checklist.md` — a non-structural layout checklist that keeps vertical heel measurements separate from perpendicular notch depth.

## Formulae

For an X:12 pitch, use `X / 12` as the rise-to-run ratio.

```
angle_degrees = atan(rise / run) × 180 / π
slope_multiplier = sqrt(1 + (rise / run)^2)
sloped_area = horizontal_area × slope_multiplier
```

The table rounds derived values to six decimal places. Recalculate at the precision required by the project; this kit is a geometry reference, not a design approval.

## Scope

This project does not select a rafter size, verify a span, approve a notch, or determine local-code compliance. Use approved drawings and the requirements adopted for the project before cutting or ordering materials.

For an interactive calculator and related guides, see [Roof Pitch Tool](https://roofpitchtool.com/).

## License

The pitch-factor table, field measurement record, birdsmouth layout checklist, and explanatory text are available under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Credit **Roof Pitch Tool**, link to this kit and the license, and indicate any changes.

The materials are also available under the existing [MIT License](LICENSE).
