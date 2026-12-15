# Lab 07 notes

## In class

### Our plan

- Use the station location and east/north displacement to draw an arrow.
- Convert positions to mm and subtract 27 September from 29 September, skipping 28 September.
- Check the results manually using `data/POMM.csv`.
- Test: East = 7 - 10 = -3 mm, North = 6 - 2 = +4 mm.

### My prediction

- East: negative (westward), the plot drops by about 40 mm.
- North: positive (northward), the plot rises by about 10 mm.

### My calculation

- Dates: 27 and 29 September 2004.
- East: (0.478120 - 0.515826) * 1000 = -37.706 mm.
- North: (1.094299 - 1.083764) * 1000 = +10.535 mm.
- Both results match the script and plots. The station moved northwest.
- Unit check: 0.517258 m = 517.258 mm. All 42 values were converted.

## At home · The full POMM record

- File: `data/POMM.NA.tenv3`, NGL final solution, IGS20, North America fixed frame.
- Date range: 1999-08-22 to 2026-11-14 (9654 observations).
- Field check: `line[23:28]` = `53275`, matching the DataFrame and its position values.
- Reference date (2004-09-27): east = 0 mm, north = 0 mm.
- Zoom: the station keeps moving after the earthquake, reaching -87 mm east by January 2005. This is less visible in the full plot. The 28 September point is between the before and after positions.
- Export: `date,east_mm,north_mm`, 2004-07-01 to 2006-12-31 (909 rows).

| Data source | East (mm) | North (mm) |
|---|---:|---:|
| Class CSV | -37.706 | +10.535 |
| Full NGL download | -37.706 | +10.535 |

### How closely do the estimates agree?

Both results match within 0.001 mm. All 42 overlapping days have the same fractional values. The constant integer values cancel during subtraction.

### Optional: When does rapid motion become hard to distinguish?

Between March and June 2005 (6-9 months after the earthquake). The movement slows to around 2-3 mm per month, close to the long-term trend.