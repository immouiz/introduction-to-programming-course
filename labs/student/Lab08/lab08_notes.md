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
  - The file has 215 separate segments. With one `plt.plot()` the end of one segment would be joined to the start of the next one, so we would get extra straight lines that cut across the map. These lines are not part of the real fault.
- Two stations near the fault, their signed offsets, and how their directions compare
  - LAND (south-west side): East -35.446 mm, North +33.787 mm, so it moved north-west.
  - MIDA (north-east side): East +22.872 mm, North -45.379 mm, so it moved south-east.
  - Both signs are flipped, so they moved in almost opposite directions. The two sides of the fault slid past each other.

### E. Date arguments

- One error I got from a date test and what caused it
  - `python map_offsets.py --before 2004-02-30` gave:
    `error: argument --before: invalid fromisoformat value: '2004-02-30'`
  - February has no 30th day, so `date.fromisoformat` can not make a date and argparse stops the program.
  - The reversed dates gave `error: --before must be earlier than --after.` That comes from my own check in `parse_args()`.

### F. Compare the runs

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| Standard | 13 | -37.706 | 10.535 | comparison unavailable |
| Later | 14 | -50.581 | 23.194 | ok |

- Change in POMM's signed offsets and what happened to the arrow length
  - East changed by -50.581 - (-37.706) = -12.875 mm and North by 23.194 - 10.535 = +12.659 mm.
  - The arrow got longer: about 39.2 mm in the standard run and about 55.6 mm in the later run.
- Which CAND observations explain its status in each run
  - Standard: CAND has 2004-09-27 but no 2004-09-29 row, so there is no offset.
  - Later: CAND has both 2004-09-27 and 2004-10-04, so the offset works (East +34.200 mm, North -50.737 mm).
- Extra period of motion included in the later comparison
  - The later run also counts the motion from 29 September to 4 October, so it includes the slow movement that went on after the earthquake.
