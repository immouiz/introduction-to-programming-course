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
