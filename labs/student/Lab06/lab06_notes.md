# Lab 06 notes

Name:

## Class

Command used to execute the script:

`py -3.12 "D:/Edu/agh/programming/introduction-to-programming-course/labs/student/Lab06/scene_report.py"`

Two report rows I checked against the rules:

- B: CLOUDY (90% cloud cover is above the 20% limit).
- F: INVALID (size is 0 MB).

Observed counts at a limit of 20:

`ELIGIBLE: 5, CLOUDY: 1, INVALID: 2`

My explanation of one loop, return, or repeated record decision:

`return results` belongs after the loop so the function processes every scene before returning the completed list. Returning inside the loop would stop after the first scene.

Agreed stopping point, if setup or time prevented completion:

None.

## At home

Predicted selected labels and sizes at an individual limit of 250 MB, before running:

I made my initial prediction and coding attempt on my other PC. The written prediction is not in this checkout; based on the CSV and rules, the expected rows are H1 (250 MB), H3 (150 MB), and H1 (100 MB).

Observed saved rows, and any explanation of a mismatch:

H1 (250 MB), H3 (150 MB), H1 (100 MB). The saved report matched the expected rows; the repeated H1 labels are separate records.

Prediction and observed result at 100 MB:

Expected H1 (100 MB) only. Running with `MAX_SIZE_MB = 100` produced that one row. I restored 250 and reran the script; it produced three rows.

One suggestion I accepted or changed and the example that checked it, or my own check if I used no LLM:

I asked the assistant to complete the marked loops. I accepted the approach of calling the supplied classifier for each scene, preserving qualifying rows, and incrementing counts from stored statuses. The class run produced 8 rows and counts of 5 eligible, 1 cloudy, and 2 invalid. The home run included H1 at exactly 250 MB, retained both qualifying H1 records, and at 100 MB selected only H1 (100 MB).
