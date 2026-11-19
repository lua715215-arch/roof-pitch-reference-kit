# Roof Pitch Reference Kit

A compact, reusable reference for roof-pitch geometry. It provides transparent formulas, a machine-readable pitch table, and a field checklist for recording a pitch before using it in a material or rafter calculation.

## What is included

- `data/pitch-factors.csv` — common X:12 pitches, their angle in degrees, grade percentage, and slope multiplier.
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

MIT. See [LICENSE](LICENSE).
