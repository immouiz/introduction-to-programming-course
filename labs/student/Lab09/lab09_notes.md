# Lab 09 notes

## In class

### Prediction and raw plot (step 4)

- POMM drifts west (east goes down) the whole time before the earthquake.
- Ruler estimate: from about 643 mm (1999.6) to about 516 mm (2004.7), so about -127 mm in 5.1 years, or about -25 mm/yr.

### Fit (step 5)

- Slope = -23.817 mm/yr. This is close to my ruler estimate and the sign is right (negative = west).
- Intercept = 48270.78 mm. This is the position the line gives for year 0, which is far outside the data, so the number looks strange.

### Residual plot (step 6)

- It is not just random scatter. There is a wave that goes up and down about once a year.
- At the end of 2003 there is a sudden drop of about 10 mm (probably the San Simeon earthquake, December 2003). After that the points stay below zero.

### Spread (step 7)

- Raw east std = 35.239 mm. Detrended east std = 5.501 mm.
- The raw number is big because it includes the steady drift of about 120 mm over 5 years. The detrended number (5.5 mm) shows the day-to-day wobble.

### Discussion

- The earthquake offset of -37.7 mm east is about 37.7 / 5.5 = 6.9 times the noise.
- A 5 mm "offset" is smaller than the noise, so I would not believe it.
- A 15 mm offset is about 2.7 times the noise. It might be real, but I would want more days to check.

## Homework

### H1. detrend tests (expected answers written before running)

- Test 1, x = [1, 3, 5]: slope 2, intercept 1, all residuals 0.
- Test 2, x = [1, 4, 5]: the line gives 4/3, 10/3, 16/3.
  - Residuals: 1 - 4/3 = -1/3, 4 - 10/3 = +2/3, 5 - 16/3 = -1/3.
  - Std = sqrt((1/9 + 4/9 + 1/9) / 3) = sqrt(2/9) = 0.4714.
- Test 3: `detrend(t, east)` gives the same std as step 7 (5.501 mm).
- All tests passed.

### H2. North

- North slope = +28.993 mm/yr. Raw std = 42.558 mm. Detrended std = 3.988 mm.
- East is negative (west) and north is positive, so POMM drifts north-west, about 39 degrees west of north.
- This is the same way the Pacific plate moves relative to North America (north-west).

### H3. Offset vs noise

- East: 37.706 / 5.501 = 6.9
- North: 10.535 / 3.988 = 2.6
- I trust the east offset more. It is almost 7 times the noise. North is only about 2.6 times the noise, so it could partly be wobble.

### H4. CRBT after 2005

- Prediction: smaller spread than POMM, and the same signs (west and north).
- File has 9069 rows. 7939 days from 2005.0130 to 2026.8693.

| | Slope (mm/yr) | Std before (mm) | Std after (mm) |
|---|---:|---:|---:|
| East | -26.878 | 168.827 | 2.486 |
| North | +34.763 | 218.347 | 2.842 |

- My prediction was right. The spread is smaller than POMM (2.5 vs 5.5 mm east), and the signs are the same, so CRBT also moves north-west.
- One straight line fits more than 20 years quite well. The residuals stay within about 8 mm.
- But they are not just random. There is still a clear wave every year.
