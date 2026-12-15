# Lab 08 notes

## In class

- POMM arrow direction and the signs that support it
  - From 2004-09-27 to 2004-09-29 POMM moved delta_east = -37.706 mm and delta_north = +10.535 mm (same as Lab 07).
  - East is negative so it moved west, North is positive so it moved a bit north. On the map the POMM arrow points mostly left (west) and slightly up.
  - MIDA points a different way: +22.872 mm East and -45.379 mm North, so its arrow goes south-east.
- How I checked the station location match
  - POMM in `stations.csv`: east_km = -1.660, north_km = 2.214. In `results/parkfield_offsets.csv` after the merge POMM has the same east_km and north_km (and the same longitude/latitude), so the left join attached the right row even though the two tables are in a different order.
  - The merged table still has 14 rows, one per station.
- CAND's missing comparison date and how the map shows it
  - `data/positions/CAND.csv` has 2004-09-27 but no row for 2004-09-29 (it jumps from 09-28 to 09-30), so `estimate_offset` returns None and the status is `comparison unavailable`.
  - CAND stays in the table with empty offsets and is drawn as a hollow circle with no arrow. The map has 13 arrows for 14 stations.

## Homework

### D. Fault trace

- What could appear if I plotted all fault rows as one line
- Two stations near the fault, their signed offsets, and how their directions compare

### E. Date arguments

- One error I got from a date test and what caused it

### F. Compare the runs

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| Standard | | | | |
| Later | | | | |

- Change in POMM's signed offsets and what happened to the arrow length
- Which CAND observations explain its status in each run
- Extra period of motion included in the later comparison
